#!/usr/bin/env python3
"""将已验证客户端的JSONL/消息JSON转为扫描器输入，并生成来源映射。

用法：convert_transcript.py input.jsonl --output normalized.jsonl
未知客户端格式拒绝转换；不根据文本猜 token。原文件不修改。
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from client_adapters import adapt, read_records
from artifact_io import write_outputs, capture_inputs


def normalize_tool(name, arguments):
    """Adapt only known native Codex tool contracts; retain all original fields."""
    args = dict(arguments)
    if name in ('exec_command', 'functions.exec_command'):
        args['command'] = args.get('cmd', '')
        return 'Bash', args
    if name in ('spawn_agent', 'collaboration.spawn_agent'):
        return 'Agent', args
    if name in ('request_user_input', 'functions.request_user_input',
                'request_user_input_async', 'functions.request_user_input_async'):
        questions = []
        for question in args.get('questions', []):
            item = dict(question)
            item['question'] = item.get('question') or item.get('title', '')
            item['options'] = [{'label': opt} if isinstance(opt, str) else opt for opt in item.get('options', [])]
            questions.append(item)
        args['questions'] = questions
        return 'AskUserQuestion', args
    return name, args


def convert(records, source, source_format='auto'):
    output, mapping, notes = [], [], []
    records = list(records)
    for line, record in records:
        message = record.get('message') if isinstance(record, dict) else None
        if (isinstance(message, dict) and message.get('usage') is not None and
                not isinstance(message['usage'], dict)):
            raise ValueError('源第%d行 message.usage 不是对象，不能识别用量口径' % line)
    # A single adapter describes one source contract. Passing native records from
    # another contract through the Claude branch would silently lose messages.
    has_codex = any(isinstance(r, dict) and r.get('type') in ('response_item', 'event_msg')
                    and isinstance(r.get('payload'), dict) for _, r in records)
    has_messages = any(isinstance(r, dict) and isinstance(r.get('message'), dict)
                       for _, r in records)
    if has_codex and has_messages:
        raise ValueError('同一源混有 Codex 原始事件与 message 记录；请按客户端分别转换后再合并扫描范围')
    records, adapter_notes, family = adapt(records, normalize_tool, source_format)
    notes.extend(adapter_notes)
    totals = None
    recognized = False
    question_tools = set()
    incomplete_usage = False

    def location(record, line):
        entry = {'normalized_line': len(output), 'source_file': str(source), 'source_line': line}
        if record.get('_source_locator'):
            entry.update(source_locator=record['_source_locator'], source_line_is_container_start=True)
        if record.get('_origin'):
            entry['origin'] = record['_origin']
        mapping.append(entry)

    def emit(message, record, line):
        output.append({'timestamp': record.get('timestamp'), 'message': message})
        location(record, line)

    for line, record in records:
        if not isinstance(record, dict):
            raise ValueError('第 %d 行不是 JSON 对象' % line)
        if family == 'claude':
            # Claude attachments contain hook outcomes; preserve those alongside messages.
            output.append(record)
            location(record, line)
            recognized = recognized or isinstance(record.get('message'), dict)
            continue
        if isinstance(record.get('message'), dict):
            recognized = True
            output.append(record)
            location(record, line)
            continue
        kind = record.get('type')
        payload = record.get('payload') or {}
        if not isinstance(payload, dict):
            raise ValueError('第 %d 行 payload 不是对象' % line)
        if kind == 'event_msg' and payload.get('type') == 'token_count':
            info = payload.get('info') or {}
            if not isinstance(info, dict):
                raise ValueError('源第%d行 token_count.info 不是对象' % line)
            current = info.get('total_token_usage')
            if isinstance(current, dict):
                fields = ('input_tokens', 'cached_input_tokens', 'output_tokens')
                if not all(type(current.get(k)) is int and current[k] >= 0 for k in fields):
                    notes.append('源第%d行 token 总账字段不完整，未转换usage' % line)
                    incomplete_usage = True
                    continue
                first_snapshot = totals is None
                previous = totals or dict.fromkeys(fields, 0)
                delta = {k: current[k] - previous[k] for k in fields}
                if any(v < 0 for v in delta.values()) or delta['cached_input_tokens'] > delta['input_tokens']:
                    notes.append('源第%d行 token 总账回退/口径冲突，未转换该段usage' % line)
                    incomplete_usage = True
                    continue
                # Invalid snapshots never become the next baseline. In
                # particular 100 -> 90 -> 110 must not be counted as 100+20.
                totals = {k: current[k] for k in fields}
                if first_snapshot or any(delta.values()):
                    emit({'role': 'assistant', 'content': [], 'usage_record_only': True, 'usage': {
                        'input_tokens': delta['input_tokens'] - delta['cached_input_tokens'],
                        'cache_read_input_tokens': delta['cached_input_tokens'],
                        'output_tokens': delta['output_tokens'],
                    }}, record, line)
            else:
                notes.append('源第%d行缺少可验证的累计 token 总账，未转换usage' % line)
                incomplete_usage = True
            continue
        if kind != 'response_item':
            if kind not in ('session_meta', 'turn_context', 'event_msg'):
                notes.append('源第%d行非消息事件未转换: %s' % (line, kind))
            continue
        recognized = True
        subtype = payload.get('type')
        if subtype == 'message' and payload.get('role') in ('user', 'assistant', 'system', 'developer'):
            content = []
            raw = payload.get('content')
            if isinstance(raw, str):
                content = raw
            elif isinstance(raw, list):
                for block in raw:
                    if not isinstance(block, dict):
                        raise ValueError('源第%d行消息块不是对象' % line)
                    block_type = block.get('type')
                    if block_type in ('input_text', 'output_text', 'text'):
                        content.append({'type': 'text', 'text': block.get('text', '')})
                    elif block_type in ('input_image', 'image'):
                        content.append({'type': 'image', 'source': block})
                    else:
                        raise ValueError('源第%d行有未支持的消息块 %s，停止以免丢失真人输入' % (line, block_type))
            else:
                raise ValueError('源第%d行消息缺少有效 content' % line)
            emit({'role': 'system' if payload['role'] == 'developer' else payload['role'], 'content': content}, record, line)
        elif subtype in ('function_call', 'custom_tool_call'):
            if not payload.get('name') or not payload.get('call_id'):
                raise ValueError('源第%d行工具调用缺少 name/call_id' % line)
            arguments = ({'raw_input': payload.get('input', '')} if subtype == 'custom_tool_call'
                         else payload.get('arguments', {}))
            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments)
                except ValueError:
                    arguments = {'unparsed_arguments': arguments}
            if not isinstance(arguments, dict):
                arguments = {'raw_arguments': arguments}
            name, arguments = normalize_tool(payload.get('name'), arguments)
            if name == 'AskUserQuestion':
                question_tools.add(payload.get('call_id'))
            emit({'role': 'assistant', 'content': [{'type': 'tool_use', 'id': payload.get('call_id'),
                  'name': name, 'input': arguments, 'original_tool_name': payload.get('name')}]}, record, line)
        elif subtype in ('function_call_output', 'custom_tool_call_output'):
            if not payload.get('call_id'):
                raise ValueError('源第%d行工具结果缺少 call_id' % line)
            emit({'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': payload.get('call_id'),
                  'content': payload.get('output', '')}]}, record, line)
            if payload.get('call_id') in question_tools:
                answer = payload.get('output')
                if isinstance(answer, str):
                    try:
                        answer = json.loads(answer)
                    except ValueError:
                        answer = None
                answers = answer.get('answers') if isinstance(answer, dict) else None
                if answers is not None and not isinstance(answers, dict):
                    raise ValueError('源第%d行原生表单 answers 不是对象' % line)
                values = []
                for key, item in (answers or {}).items():
                    selected = item.get('answers') if isinstance(item, dict) else None
                    if isinstance(selected, list) and selected and all(isinstance(v, str) for v in selected):
                        values.append('%s: %s' % (key, '；'.join(selected)))
                if values:
                    emit({'role': 'user', 'content': '\n'.join(values),
                          'reconstructed_from_tool_answer': True}, record, line)
                    notes.append('源第%d行原生提问工具中的明确用户答案还原为一回合；若另有重复user消息须在清洗阶段去重' % line)
        elif subtype in ('reasoning', 'compaction'):
            notes.append('源第%d行未支持 response_item 类型: %s' % (line, subtype))
        else:
            raise ValueError('源第%d行未支持 response_item 类型 %s，停止以免遗漏流程证据' % (line, subtype))
    if not recognized or not output:
        raise ValueError('未找到已支持的原始消息记录；请使用客户端API历史/原始会话记录，或提供脱敏格式样例')
    if totals is not None:
        notes.append('token按累计总账差值去重；首份快照按文件内可见总账计，不能据此拆分截取范围内的精确usage')
    elif family in ('native', 'claude', 'codex'):
        notes.append('未取得 Codex 累计token总账；原有Claude usage保留，缺失usage不得写成0消耗')
    notes.append('工具统计仅覆盖已适配契约；其他工具和编排脚本原文保留。须对照原始工具记录核验，不把未识别计数当作实际0次')
    if output and notes:
        output[0] = dict(output[0], conversion_warnings=notes)
    if incomplete_usage:
        output[0] = dict(output[0], conversion_metrics={'token_usage_incomplete': True})
    return output, {'source': str(source), 'detected_format': family, 'line_map': mapping, 'notes': notes,
                    'metric_coverage': {'token_usage_incomplete': incomplete_usage},
                    'scope': '已验证的Claude/Codex/Zero/JoyClaw/JoyCode/One记录结构；具体指标可得性见notes，未知变体需另验证'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--format', choices=('auto', 'claude', 'codex', 'zero', 'joyclaw', 'joycode', 'one'), default='auto')
    args = parser.parse_args(argv)
    try:
        if args.source.resolve() == args.output.resolve():
            raise ValueError('输出不能覆盖原始记录')
        expected = capture_inputs([args.source])
        original = args.source.read_bytes()
        records = read_records(args.source)
        if args.source.read_bytes() != original:
            raise ValueError('读取期间原始记录已变更，请固定本次会话快照后重试')
        normalized, manifest = convert(records, args.source.resolve(), args.format)
        manifest['source_sha256'] = hashlib.sha256(original).hexdigest()
        if args.output.exists() or args.output.with_suffix('.map.json').exists():
            raise ValueError('转换输出已存在，请选择新的输出路径，避免覆盖证据')
        write_outputs([
            (args.output, ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in normalized)),
            (args.output.with_suffix('.map.json'), json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'),
        ], inputs=(args.source,), expected_inputs=expected)
    except (OSError, ValueError) as exc:
        print('转换失败: %s' % exc, file=sys.stderr)
        return 2
    print('已转换 %d 行；证据行号对应关系见 %s' % (len(normalized), args.output.with_suffix('.map.json')))
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())

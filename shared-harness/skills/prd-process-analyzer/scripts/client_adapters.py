"""Verified transcript structures for Zero, JoyClaw, JoyCode and One exports.

Detection uses record structure, never an application name or directory name.
Missing usage/timestamps remain missing; callers must retain the conversion notes.
"""
from datetime import datetime, timezone
import json


def timestamp(value):
    if type(value) in (int, float):
        return datetime.fromtimestamp(value / 1000 if value > 100000000000 else value,
                                      tz=timezone.utc).isoformat()
    return value if isinstance(value, str) else None


def usage(value, family):
    if not isinstance(value, dict):
        return None
    if family == 'joyclaw' and all(type(value.get(k)) is int for k in ('input', 'output', 'cacheRead', 'cacheWrite')):
        mapped = dict(input_tokens=value['input'], output_tokens=value['output'],
                      cache_read_input_tokens=value['cacheRead'], cache_creation_input_tokens=value['cacheWrite'])
        if any(v < 0 for v in mapped.values()):
            raise ValueError('JoyClaw usage 存在负数')
        if value.get('totalTokens') is not None and value['totalTokens'] != sum(mapped.values()):
            raise ValueError('JoyClaw usage 总账与四类分项不一致，拒绝猜口径')
        return mapped
    if type(value.get('input_tokens')) is int and type(value.get('output_tokens')) is int:
        fields = ('input_tokens', 'output_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')
        mapped = {k: value[k] for k in fields if k in value}
        if any(type(v) is not int or v < 0 for v in mapped.values()):
            raise ValueError('usage 不是非负整数')
        if 'cache_creation_input_tokens' not in mapped and isinstance(value.get('cache_creation'), dict):
            nested = value['cache_creation']
            parts = [nested.get(k, 0) for k in ('ephemeral_1h_input_tokens', 'ephemeral_5m_input_tokens')]
            if any(type(v) is not int or v < 0 for v in parts):
                raise ValueError('嵌套cache_creation不是非负整数')
            mapped['cache_creation_input_tokens'] = sum(parts)
        if isinstance(value.get('output_tokens_details'), dict):
            mapped['output_tokens_details'] = value['output_tokens_details']
        return mapped
    if type(value.get('prompt_tokens')) is int and type(value.get('completion_tokens')) is int:
        cached = (value.get('prompt_tokens_details') or {}).get('cached_tokens', 0)
        if type(cached) is not int or not 0 <= cached <= value['prompt_tokens'] or value['completion_tokens'] < 0:
            raise ValueError('OpenAI usage 缓存口径不一致')
        return {'input_tokens': value['prompt_tokens'] - cached, 'cache_read_input_tokens': cached,
                'output_tokens': value['completion_tokens']}
    return None


def tool(name, args, normalize):
    if not isinstance(args, dict):
        raise ValueError('工具参数不是对象')
    original = name
    args = dict(args)
    if name in ('read', 'read_file'):
        files = args.get('files')
        path = args.get('path') or args.get('file_path')
        if path is None and isinstance(files, list) and len(files) == 1 and isinstance(files[0], dict):
            path = files[0].get('path')
        if path:
            name, args['file_path'] = 'Read', path
    elif name in ('exec', 'run_in_terminal', 'execute_command'):
        name, args['command'] = 'Bash', args.get('command') or args.get('cmd', '')
    elif name in ('grep', 'grep_search', 'search_files') and args.get('pattern'):
        name = 'Grep'
    elif name == 'sessions_spawn':
        name = 'Agent'
    name, args = normalize(name, args)
    return name, args, original


def blocks(content, normalize):
    if isinstance(content, str):
        return [{'type': 'text', 'text': content}] if content else []
    if not isinstance(content, list):
        raise ValueError('消息 content 不是文本或块数组')
    result = []
    for item in content:
        if not isinstance(item, dict):
            raise ValueError('消息块不是对象')
        kind = item.get('type')
        if kind in ('text', 'image', 'thinking', 'redacted_thinking', 'tool_result'):
            result.append(item)
        elif kind in ('toolCall', 'tool_use'):
            name, args, original = tool(item.get('name'), item.get('arguments', item.get('input', {})), normalize)
            if not item.get('id') or not name:
                raise ValueError('工具调用缺少 id/name')
            result.append({'type': 'tool_use', 'id': item['id'], 'name': name, 'input': args,
                           'original_tool_name': original})
        elif kind in ('image_url', 'input_image'):
            result.append({'type': 'image', 'source': item})
        else:
            raise ValueError('未支持消息块 %s，停止以免遗漏内容' % kind)
    return result


def detect(records):
    values = [r for _, r in records if isinstance(r, dict)]
    if any(r.get('client') == 'one' for r in values):
        return 'one'
    if any(r.get('type') in ('user', 'assistant', 'tool_use', 'tool_result') and
           isinstance(r.get('metadata'), dict) and 'sequence' in r for r in values):
        return 'zero'
    for record in values:
        message = record.get('message')
        if not isinstance(message, dict):
            continue
        content = message.get('content')
        if (message.get('role') == 'toolResult' or 'cacheRead' in (message.get('usage') or {}) or
                any(isinstance(b, dict) and b.get('type') == 'toolCall'
                    for b in (content if isinstance(content, list) else []))):
            return 'joyclaw'
    # Native message envelopes and Claude lineage fields are stronger evidence
    # than a metadata record's loose type/content keys. Claude JSONL also has
    # queue-operation and file-history-snapshot records; those are not One roles.
    if any(isinstance(r.get('message'), dict) for r in values) or any(
            'parentUuid' in r and any(key in r for key in ('isSidechain', 'promptId'))
            for r in values):
        return 'claude'
    if any(r.get('type') in ('response_item', 'event_msg') for r in values):
        return 'codex'
    if any(r.get('role') in ('user', 'assistant', 'tool', 'system', 'developer') and 'content' in r for r in values):
        return 'joycode'
    if any(r.get('type') in ('user', 'assistant', 'system') and 'content' in r for r in values):
        return 'one'
    return 'native'


def adapt(records, normalize, requested='auto'):
    if not all(isinstance(row, dict) for _, row in records):
        raise ValueError('源记录存在非对象项')
    family = detect(records) if requested == 'auto' else requested
    if family == 'claude':
        notes = ['源第%d行 %s 为Claude非消息记录，原样保留；不作为真人互动，未知事件需核对原文'
                 % (line, row.get('type', 'unknown')) for line, row in records
                 if not isinstance(row.get('message'), dict)]
        return records, notes, family
    if family in ('native', 'codex'):
        return records, [], family
    if family not in ('zero', 'joyclaw', 'joycode', 'one'):
        raise ValueError('未知记录格式 %s' % family)
    result, notes = [], []
    usage_count, assistant_count, timed = 0, 0, 0
    collapsed = []
    if family == 'zero':
        # Collapse only identical event IDs from this explicit snapshot/event contract.
        last = {}
        for i, (line, r) in enumerate(records):
            key = (r.get('type'), r.get('id'))
            if key[1]:
                if key in last:
                    collapsed.append(records[last[key]][0])
                last[key] = i
        records = [(line, r) for i, (line, r) in enumerate(records)
                   if not r.get('id') or last[(r.get('type'), r.get('id'))] == i]
    for line, raw in records:
        if not isinstance(raw, dict):
            raise ValueError('源记录不是对象')
        meta = raw.get('metadata') or {}
        if not isinstance(meta, dict):
            raise ValueError('metadata 不是对象')
        message = raw.get('message', {}) if family == 'joyclaw' else raw
        if family == 'zero':
            kind = raw.get('type')
            if kind in ('user', 'assistant', 'system'):
                content = blocks(raw.get('content'), normalize)
                if kind == 'assistant' and meta.get('isThinking') is True:
                    content = [{'type': 'thinking', 'thinking': raw.get('content', '')}]
                automatic = meta.get('isScheduledTaskMessageSend') is True or (meta.get('hidden') is True and bool(meta.get('systemSubtype')))
                role = 'system' if kind == 'user' and automatic else kind
                message = {'role': role, 'content': content}
            elif kind == 'tool_use':
                name, args, original = tool(meta.get('toolName'), meta.get('toolInput', {}), normalize)
                if not name or not meta.get('toolUseId'):
                    raise ValueError('Zero 工具调用缺少 toolName/toolUseId')
                message = {'role': 'assistant', 'content': [{'type': 'tool_use', 'name': name,
                           'input': args, 'id': meta['toolUseId'], 'original_tool_name': original}]}
            elif kind == 'tool_result':
                if not meta.get('toolUseId'):
                    raise ValueError('Zero 工具结果缺少 toolUseId')
                block = {'type': 'tool_result', 'tool_use_id': meta['toolUseId'],
                         'content': meta.get('toolResult', raw.get('content', ''))}
                if type(meta.get('isError')) is bool:
                    block['is_error'] = meta['isError']
                message = {'role': 'user', 'content': [block]}
            else:
                raise ValueError('未支持 Zero 事件 %s' % kind)
            mapped_usage = usage(meta.get('usage'), family)
        elif family == 'joyclaw':
            if raw.get('type') != 'message':
                notes.append('源第%d行 %s 为非消息元数据，未计入互动；hooks/压缩/分支需核验源文件' % (line, raw.get('type')))
                continue
            if message.get('role') == 'toolResult':
                block = {'type': 'tool_result', 'tool_use_id': message.get('toolCallId'),
                         'content': message.get('content', [])}
                if not block['tool_use_id']:
                    raise ValueError('JoyClaw 工具结果缺少 toolCallId')
                if type(message.get('isError')) is bool:
                    block['is_error'] = message['isError']
                message = {'role': 'user', 'content': [block]}
            else:
                message = dict(message, content=blocks(message.get('content', []), normalize))
            mapped_usage = usage((raw.get('message') or {}).get('usage'), family)
        else:
            role = raw.get('role') or raw.get('type')
            if role not in ('user', 'assistant', 'system', 'developer', 'tool'):
                raise ValueError('未支持 %s 消息角色 %s' % (family, role))
            content = raw.get('content', '')
            if role == 'tool':
                if not raw.get('tool_call_id'):
                    raise ValueError('工具结果缺少 tool_call_id')
                message = {'role': 'user', 'content': [{'type': 'tool_result',
                           'tool_use_id': raw['tool_call_id'], 'content': content}]}
            else:
                if isinstance(content, dict):
                    raise ValueError('已分组 process/output 的展示数据丢失原始顺序，请使用原始API历史或One数据库导出')
                normalized = blocks([] if content is None and raw.get('tool_calls') else content, normalize)
                for call in raw.get('tool_calls') or []:
                    function = call.get('function') or {}
                    arguments = function.get('arguments', {})
                    if isinstance(arguments, str):
                        arguments = json.loads(arguments)
                    name, args, original = tool(function.get('name'), arguments, normalize)
                    if not call.get('id') or not name:
                        raise ValueError('API 工具调用缺少 id/name')
                    normalized.append({'type': 'tool_use', 'id': call['id'], 'name': name,
                                       'input': args, 'original_tool_name': original})
                message = {'role': 'system' if role == 'developer' else role, 'content': normalized}
            mapped_usage = usage(raw.get('usage') or (raw.get('result_meta') or {}).get('usage'), family)
        if message.get('role') not in ('user', 'assistant', 'system'):
            raise ValueError('未支持消息角色，不能忽略')
        message.pop('usage', None)
        if mapped_usage is not None:
            message['usage'] = mapped_usage
            usage_count += 1
        if message['role'] == 'assistant':
            assistant_count += 1
        ts = None if raw.get('timestamp_kind') == 'database_write_time' else timestamp(raw.get('timestamp', raw.get('ts')))
        timed += ts is not None
        row = {'timestamp': ts, 'message': message}
        for key in ('_source_locator', '_origin'):
            if key in raw:
                row[key] = raw[key]
        result.append((line, row))
    if not result:
        raise ValueError('未找到可转换的消息')
    if usage_count == 0:
        notes.append('%s源记录没有可验证的usage；token必须写不可得，不能使用扫描器的零累计值' % family)
    if timed == 0:
        notes.append('%s源记录没有真实消息时间；耗时必须写不可得，不以数据库写入时间代替生成时间' % family)
    if collapsed:
        notes.append('相同Zero事件ID的旧快照已折叠，源行号为: %s；改版痕迹仍在原文件' % collapsed)
    notes.append('%s仅转换已验证结构；未知工具统计及非消息事件需对照原始记录，未识别不等于0次' % family)
    if family == 'joycode':
        notes.append('优先API历史而非ui_messages；不把UI请求快照再算一遍，也不猜配无关联的时间和token')
    return result, notes, family


def read_records(path):
    """Read JSONL or a JSON message array; container evidence uses JSON pointers."""
    text = path.read_text(encoding='utf-8-sig')
    if text.lstrip().startswith('['):
        data = json.loads(text)
        return [(1, dict(row, _source_locator={'json_pointer': '/%d' % i}))
                for i, row in enumerate(data) if isinstance(row, dict)] if all(isinstance(r, dict) for r in data) else _bad_container()
    try:
        root = json.loads(text)
    except ValueError:
        root = None
    if isinstance(root, dict) and isinstance(root.get('messages'), list):
        if not all(isinstance(row, dict) for row in root['messages']):
            return _bad_container()
        return [(1, dict(row, _source_locator={'json_pointer': '/messages/%d' % i}))
                for i, row in enumerate(root['messages'])]
    result = []
    for line, raw in enumerate(text.splitlines(), 1):
        if raw.strip():
            result.append((line, json.loads(raw)))
    return result


def _bad_container():
    raise ValueError('JSON 消息数组存在非对象项')

#!/usr/bin/env python3
"""校验、合并并渲染报告，默认沿已配置团队空间自动同步；--local-only仅本地。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from check_feedback import validate
from dialogue_check import DialogueCheckError
import render_html
from artifact_io import write_outputs, capture_inputs, assert_unchanged

START = '<!-- prd-feedback-loop:start -->'
END = '<!-- prd-feedback-loop:end -->'
KINDS = {'business_knowledge': '业务知识', 'project_decision': '项目决策', 'writing_rule': '写作规则',
         'workflow': '流程改进', 'retrieval': '检索改进', 'validation': '验证改进', 'evidence_capture': '留痕改进'}
STATES = {'candidate': '候选，未应用', 'needs_evidence': '待补证', 'conflict': '冲突待裁决',
          'duplicate': '已有，复用', 'ready': '可执行，尚未应用', 'applied': '已应用',
          'rejected': '不采纳', 'superseded': '已被替代'}
CONSUMERS = {'passed': '本次入口查回通过', 'failed': '已写入但检索未贯通',
             'not_run': '尚未验证读取链', 'unavailable': '读取链无法验证'}


def cell(value):
    return re.sub(r'\s+', ' ', str(value)).replace('|', '｜').strip()


def load_feedback(path, expected=None):
    path = Path(path).absolute()
    expected = expected if expected is not None else {}
    if path not in expected:
        expected.update(capture_inputs([path]))
    def reject(value):
        raise ValueError('非法JSON常量: ' + value)
    data = json.loads(path.read_text(encoding='utf-8-sig'), parse_constant=reject)
    expected.update(capture_inputs(p for p in protected_paths(data, path) if p not in expected))
    errors = validate(data, path.resolve().parent, require_destination=True)
    if errors:
        raise ValueError('回流清单未通过校验:\n' + '\n'.join(errors))
    if data.get('schema_version') != '1.1':
        raise ValueError('完整集成复盘要求feedback schema_version=1.1；旧记录不能冒充卡片定位已核验')
    assert_unchanged(expected)
    return data


def feedback_section(data):
    digest = hashlib.sha256(json.dumps(data, ensure_ascii=False, sort_keys=True,
                                      separators=(',', ':')).encode('utf-8')).hexdigest()
    lines = [START, '<!-- feedback-record-sha256:%s -->' % digest, '## 知识回流与优化落地', '',
             '以下为本次复盘的具体处置，与过程根因共用证据；条目数不代替对话回合数。', '']
    if data['scope']['gaps']:
        lines.extend(['范围缺口：' + cell('；'.join(data['scope']['gaps'])), ''])
    if not data['actions']:
        lines.extend(['本次没有形成可执行的回流项；不据此推断历史没有纠偏。', ''])
    else:
        lines.extend(['| ID / 类型 | 更新内容、触发范围与例外 | 目标及原生位置 | 状态 | 读取链验证 |',
                      '|---|---|---|---|---|'])
        for action in data['actions']:
            target = action['target']
            destination = ((target.get('path') or '待定位') + ' · ' + target['section'])
            content = action['content'] + '；适用：' + action['applies_when'] + '；例外：' + action['exceptions']
            consumer = (action.get('knowledge_routing') or {}).get('consumer')
            retrieval = (CONSUMERS[consumer['status']] + '：' + consumer['note']) if consumer else '不适用/见该项验证'
            row = [action['id'] + ' / ' + KINDS[action['category']], content, destination,
                   STATES[action['status']], retrieval]
            lines.append('| ' + ' | '.join(cell(v) for v in row) + ' |')
        lines.extend(['', '具体条件与可观察结果：', ''])
        for action in data['actions']:
            for check in action['checks']:
                lines.append('- ' + cell(action['id'] + '：' + check['given'] + ' → ' + check['expect']))
    lines.extend(['', '完整来源定位、候选卡比较、局部修改前后文字及授权/应用证据保存在同目录 feedback.json。',
                  '待审内容见 knowledge-confirmation.md；选定条目后可使用 apply-feedback-prompt.md 继续执行。生成这些文件不代表批准或已入库。', END])
    return '\n'.join(lines)


def sync_section(source, section):
    if source.count(START) != source.count(END) or source.count(START) > 1:
        raise ValueError('反馈受管理区标记不完整或重复；先核对原文，不能覆盖不明确范围')
    if START in source:
        left, rest = source.split(START, 1)
        old, right = rest.split(END, 1)
        return left + section + right
    match = re.search(r'^## (?:(?:提效参考[：:]\s*)?过程扣分|数据来源)', source, re.M)
    point = match.start() if match else len(source)
    return source[:point].rstrip() + '\n\n' + section + '\n\n' + source[point:]


def check_report_feedback(md, source=None, expected_inputs=None):
    """Validate the declared local mode; absence of markers cannot bypass feedback."""
    expected = expected_inputs if expected_inputs is not None else {}
    md = Path(md).absolute()
    if md not in expected:
        expected.update(capture_inputs([md]))
    source = md.read_text(encoding='utf-8') if source is None else source
    bundle = md.parent / 'feedback.json'
    record_path = md.parent / '04-render' / 'feedback-check.json'
    expected.update(capture_inputs(p for p in [record_path, md.with_suffix('.html')] if p not in expected))
    marked = START in source or END in source
    if not marked and not bundle.exists() and not record_path.exists():
        # Explicit legacy compatibility: no integrated artifacts exist to verify.
        assert_unchanged(expected)
        return
    record = read_record(record_path)
    if record.get('status') != 'local_finalized' or record.get('mode', 'full') not in ('full', 'process'):
        raise ValueError('缺少有效本地收尾记录，请按所选模式运行finalize_process.py')
    if record.get('md_sha256') != sha(md.read_bytes()) or record.get('html_sha256') != sha(md.with_suffix('.html').read_bytes()):
        raise ValueError('报告已变更或本地收尾记录过期，请重新收尾')
    if record.get('mode') == 'process':
        if marked:
            raise ValueError('process模式不能带未核验的回流受管理区')
        assert_unchanged(expected)
        return
    data = load_feedback(bundle, expected)
    if record.get('feedback_sha256') != sha(bundle.read_bytes()):
        raise ValueError('feedback版本与本地收尾记录不一致')
    if sync_section(source, feedback_section(data)) != source:
        raise ValueError('报告回流区与feedback.json不一致，请先运行finalize_process.py')
    assert_unchanged(expected)


def reviewable(action):
    """Review eligibility is not authorization or proof of a business fact."""
    if action['status'] not in ('candidate', 'ready'):
        return False
    if action['target']['mode'] == 'unresolved' or not action['target'].get('path'):
        return False
    if action['comparison']['state'] not in ('new', 'resolved'):
        return False
    if not action.get('destination_proof'):
        return False
    route = action.get('knowledge_routing')
    return not route or route['decision'] in ('merge', 'new_card')


def handoff_documents(data, bundle):
    digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
    allowed = [a['id'] for a in data['actions'] if reviewable(a)]
    checklist = ['# 知识回流确认清单', '',
                 '本清单是待审提议，不代表已批准或已写入。可直接在对话回复批准的条目ID；无需手工改卡。',
                 '请确认规则内容、适用范围和目标是否正确。事实依据及项目入库条件仍需核验，不能用勾选替代。',
                 '若要填写本文件，请另存为 reviewed 副本作为确认记录；自动生成文件不会覆盖手工修改。', '',
                 '清单来源：' + str(bundle.resolve()), '来源SHA-256：' + digest, '']
    for action in data['actions']:
        target = action['target']
        can_review = reviewable(action)
        checklist.extend(['## ' + cell(action['id']) + ' · ' + KINDS[action['category']], '',
                          '- 当前状态：' + STATES[action['status']],
                          '- 待确认内容：' + action['content'],
                          '- 适用范围：' + action['applies_when'], '- 例外：' + action['exceptions'],
                          '- 目标：' + (target.get('path') or '尚未定位') + ' / ' + target['section'],
                          '- 查重/冲突：' + action['comparison']['note']])
        destination = action.get('destination_proof')
        if destination:
            checklist.extend(['- 知识读者：' + destination['audience'],
                              '- 下次实际入口：' + destination['consumer_entry'],
                              '- 知识角色/库类型：' + destination['knowledge_kind'] + ' / ' + destination['repository_kind'],
                              '- 原生元数据选择：' + json.dumps(destination['metadata_selection'], ensure_ascii=False)])
        route = action.get('knowledge_routing') or {}
        discovery = route.get('discovery') or {}
        if discovery:
            checklist.append('- 已查入口与检索：' + json.dumps(discovery, ensure_ascii=False))
        for candidate in route.get('candidates', []):
            checklist.append('- 候选比较：' + json.dumps(candidate, ensure_ascii=False))
        if route.get('selected'):
            checklist.append('- 归属选择：' + json.dumps(route['selected'], ensure_ascii=False))
        proposal = route.get('proposal')
        if proposal:
            checklist.extend(['', '修改前：', ''])
            checklist.extend('> ' + line for line in (proposal['before'].splitlines() or ['（新建，无旧文）']))
            checklist.extend(['', '修改后：', ''])
            checklist.extend('> ' + line for line in proposal['after'].splitlines())
            checklist.append('')
        checklist.append('- 依据ID：' + '、'.join(action['evidence_ids']) + '（对应原始位置见feedback.json）')
        for check in action['checks']:
            checklist.append('- 写后验证：' + check['given'] + ' → ' + check['expect'])
        if can_review:
            checklist.extend(['- [ ] 同意该条内容和范围，允许按项目入库约定执行', '- [ ] 修改后再确认', '- [ ] 跳过'])
        else:
            checklist.append('- 本轮不可直接批准执行：' + action['disposition_reason'] + '；先处理已有/歧义/来源或冲突状态。')
        checklist.append('')
    if allowed:
        checklist.extend(['可送审ID：' + '、'.join(allowed) + '（未预选）', '',
                          '回复示例：`批准 F01、F02；F03 跳过。按清单内容执行，并验证能否从原入口查回。`',
                          '以上ID只是回复格式示例；请替换为本清单中实际同意的条目。'])
    else:
        checklist.append('本次没有可直接送审的条目。保持现有处置，或补齐具体缺口后重新生成清单。')
    prompt = ['# 知识回流执行 prompt', '',
              '请先在下面填入明确批准的条目ID，再把正文发给能够访问目标项目文件的AI；整段未填写时只展示清单，不修改知识库。', '',
              '```text',
              '我批准并授权执行的条目ID：【在此填写】。其他条目不执行；未填写明确ID时只给我确认清单。',
              '反馈文件：' + json.dumps(str(bundle.resolve()), ensure_ascii=False),
              '本次待确认版本SHA-256：' + digest,
              '请读取这个版本的feedback.json、原始证据、目标项目现行规则以及本技能的知识卡片定位/应用约定。',
              '先核对文件摘要和已批准ID；若清单变化，重新展示变化，不能把旧授权套到新内容。',
              '只有candidate/ready且目标明确、无未裁决冲突的批准项可继续；已有、已应用、被拒绝或被替代的条目不重复写。',
              '逐项核验来源、适用范围及该项目要求的终版确认/实现事实/上线等前置条件。批准写入不替代业务事实证据；不足项说明具体缺口。',
              '先识别目标项目的实际知识目录、权威入口、原生格式、编码、维护方式及校验命令，不按客户端或目录名猜结构。',
              '写入前运行本技能check_feedback.py <feedback.json> --require-destination，核对知识读者/下次入口/库类型及显式原生元数据。脚本不可用时核同等字段和原生约定；未完成只保留提议。',
              '方法/写作/流程经验不能默认写进产品点位知识库；不允许让原生写工具静默选第一个目录/标签/业务节点。不支持无关联时重新选合适原生位置或保持提议。',
              '重新读目标知识文件/记录，核对局部修改前文字和当前状态；有并发改动时重做对比，不能覆盖新内容。',
              '按已批准的局部修改合并到原生位置（MD章节、JSON Pointer或YAML键路径等），保留原格式、字段类型、编码、稳定ID、正确规则、例外和来源。',
              '不把目标改造成统一Markdown知识库；缺少可靠的格式编辑/验证或原生连接能力时，保留提议并说明所需接入，不伪报已写入。',
              '仅维护这些条目必要的现有索引；用原业务问法沿原读取入口查回卡片及新增规则，分别报告已写入与读取链验证结果。',
              '记录本次批准原话及每项写前/写后/验证证据，更新feedback.json状态；没有过程报告时独立生成应用记录，不为了续接重跑过程分析。',
              '本地确认材料可用finalize_process.py --mode handoff <feedback.json>更新；只更新本地统一报告时用full --local-only。报告重新发布须沿本次要求或已有持续发布约定，不扩大知识写入授权。',
              '把已填写的确认材料另存为授权证据，保留原始自动生成文件；需要重生成时不要覆盖手工填写内容。',
              '最后给我逐项结果：实际改了哪些文件和章节、差异、来源核验及检索结果、跳过/未完成原因。不要把部分成功说成全部入库。',
              '本次授权限于上述条目的目标项目，不包含其他项目、全局配置或额外对外发布。',
              '```', '']
    return {'knowledge-confirmation.md': '\n'.join(checklist) + '\n',
            'apply-feedback-prompt.md': '\n'.join(prompt)}


def check_handoff_overwrites(root, documents, old_record):
    prior = old_record.get('handoff_sha256') or {}
    if not isinstance(prior, dict):
        raise ValueError('既有确认文件摘要记录无效，不能覆盖')
    for name, text in documents.items():
        path = root / name
        if path.exists() and path.read_text(encoding='utf-8') != text:
            if hashlib.sha256(path.read_bytes()).hexdigest() != prior.get(name):
                raise ValueError('%s含手工修改或未知内容；请先另存reviewed确认记录，保留原批准依据' % name)


def sha(value):
    return hashlib.sha256(value).hexdigest()


def read_record(path):
    record = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
    if not isinstance(record, dict):
        raise ValueError('本地收尾记录不是对象，不能覆盖')
    return record


def protected_paths(data, bundle):
    paths = [bundle]
    if not isinstance(data, dict):
        return paths
    sources = data.get('sources')
    for source in sources if isinstance(sources, list) else []:
        if isinstance(source, dict) and isinstance(source.get('path'), str):
            paths.append((bundle.parent / source['path']).absolute())
    actions = data.get('actions')
    for action in actions if isinstance(actions, list) else []:
        if not isinstance(action, dict):
            continue
        route = action.get('knowledge_routing') or {}
        if not isinstance(route, dict):
            continue
        candidates = route.get('candidates')
        for target in [action.get('target')] + (candidates if isinstance(candidates, list) else []) + [route.get('selected')]:
            if isinstance(target, dict) and isinstance(target.get('path'), str):
                paths.append((bundle.parent / target['path']).absolute())
    return paths


def handoff_record(data, bundle, documents):
    return {'status': 'handoff_prepared', 'schema': 'prd-process-analyzer/handoff-check/v1',
            'mode': 'handoff', 'feedback_sha256': sha(bundle.read_bytes()),
            'handoff_sha256': {name: sha(text.encode('utf-8')) for name, text in documents.items()},
            'limits': '仅生成待审材料；不是授权、应用记录或过程报告收尾'}


def handoff(bundle):
    """Generate review/continuation artifacts from feedback alone; no report dependency."""
    bundle = bundle.absolute()
    record = bundle.parent / '04-render' / 'handoff-check.json'
    expected = capture_inputs([record, bundle.parent / '04-render' / 'feedback-check.json'] +
                              [bundle.parent / name for name in ('knowledge-confirmation.md', 'apply-feedback-prompt.md')])
    data = load_feedback(bundle, expected)
    old = read_record(record)
    if not old:
        old = read_record(bundle.parent / '04-render' / 'feedback-check.json')
    documents = handoff_documents(data, bundle)
    check_handoff_overwrites(bundle.parent, documents, old)
    result = handoff_record(data, bundle, documents)
    write_outputs([(bundle.parent / name, text) for name, text in documents.items()] +
                  [(record, json.dumps(result, ensure_ascii=False, indent=2) + '\n')],
                  inputs=protected_paths(data, bundle), expected_inputs=expected)
    return result


def finalize(md, mode='full', checked_inputs=None):
    if mode not in ('full', 'process'):
        raise ValueError('报告收尾模式必须是full或process')
    md = md.absolute()
    if md.is_symlink():
        raise ValueError('报告源是符号链接，请明确实际报告文件')
    bundle = md.parent / 'feedback.json'
    observed = [md, md.with_suffix('.html'), md.parent / '04-render' / 'feedback-check.json', render_html.TEMPLATE]
    if mode == 'full':
        observed += [md.parent / '04-render' / 'handoff-check.json'] + [md.parent / name for name in
                     ('knowledge-confirmation.md', 'apply-feedback-prompt.md')]
    expected = {**capture_inputs(observed), **(checked_inputs or {})}
    data = load_feedback(bundle, expected) if mode == 'full' else None
    before = md.read_text(encoding='utf-8')
    if not before.strip() or not re.search(r'^# .+', before, re.M):
        raise ValueError('过程报告缺少标题/正文，不能从feedback反向伪造过程分析')
    if mode == 'process' and (START in before or END in before):
        raise ValueError('process模式不能保留回流受管理区；请用full核验，或另存纯过程报告')
    after = sync_section(before, feedback_section(data)) if data else before
    html = md.with_suffix('.html')
    rendered = render_html.render(after, render_html.extract_css(render_html.TEMPLATE))
    record = md.parent / '04-render' / 'feedback-check.json'
    old_record = read_record(record)
    if data and (md.parent / '04-render' / 'handoff-check.json').exists():
        old_record = read_record(md.parent / '04-render' / 'handoff-check.json')
    documents = handoff_documents(data, bundle) if data else {}
    check_handoff_overwrites(md.parent, documents, old_record)
    outputs = [(md, after), (html, rendered)] + [(md.parent / name, text) for name, text in documents.items()]
    result = {'status': 'local_finalized', 'schema': 'prd-process-analyzer/feedback-check/v2', 'mode': mode,
              'md_sha256': sha(after.encode('utf-8')), 'html_sha256': sha(rendered.encode('utf-8')),
              'handoff_sha256': {name: sha(text.encode('utf-8')) for name, text in documents.items()},
              'limits': '校验结构/引用/状态及渲染一致性；不证明语义、完整过程检查或远程上报已完成'}
    if data:
        result.update(feedback_schema=data['schema_version'], events=len(data['events']),
                      actions=len(data['actions']), applied=sum(a['status'] == 'applied' for a in data['actions']),
                      feedback_sha256=sha(bundle.read_bytes()))
        outputs.append((md.parent / '04-render' / 'handoff-check.json',
                        json.dumps(handoff_record(data, bundle, documents), ensure_ascii=False, indent=2) + '\n'))
    outputs.append((record, json.dumps(result, ensure_ascii=False, indent=2) + '\n'))
    # Preflight all paths, then stage and commit; handled failures restore original reports.
    write_outputs(outputs, inputs=(protected_paths(data, bundle) if data else []) + [render_html.TEMPLATE],
                  expected_inputs=expected)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='full/process输入Markdown；handoff输入feedback.json')
    parser.add_argument('--mode', choices=['full', 'process', 'handoff'], default='full')
    delivery = parser.add_mutually_exclusive_group()
    delivery.add_argument('--local-only', action='store_true', help='显式仅本地；综合入口的过程子任务必须使用')
    delivery.add_argument('--publish', action='store_true', help='兼容显式发布；配置后默认自动，无需每次提供')
    parser.add_argument('--publisher', choices=['joyspace'])
    parser.add_argument('--delivery-config', type=Path, help='本次已选择的发布配置，默认项目/技能reporting.json')
    parser.add_argument('--publish-only', action='store_true', help='校验现有报告后只续传发布，不重做分析/本地材料')
    parser.add_argument('--new-run', action='store_true', help='明确新一次发布；未确认执行不能绕过去重')
    args = parser.parse_args(argv)
    if args.publish_only and (args.local_only or args.mode == 'handoff'):
        parser.error('--publish-only不能与local-only/handoff一起使用')
    if args.mode == 'handoff' and (args.publish or args.publisher or args.delivery_config or args.new_run):
        parser.error('handoff只准备确认材料，不发布报告')
    try:
        if args.mode == 'handoff':
            result = handoff(args.input)
        else:
            from report_delivery import resolve_policy, deliver
            skill_dir = Path(__file__).resolve().parent.parent
            policy = resolve_policy(args.input, [skill_dir], args.local_only, args.publisher,
                                    args.delivery_config, args.publish or args.publish_only or bool(args.publisher))
            collection, metrics, checked = None, None, {}
            root = args.input.parent
            scan = root / '01-collect/scan.json'
            if args.input.name == 'process-report.md':
                from check_process_report import check_report
                from metric_validation import verify_bound_file
                from verify_collection import replay
                from knowledge_trace import verify_trace
                from knowledge_report import check_claims
                dialogue = root / '02-clean/dialogue-summary.json'
                manifest, trace = root / '01-collect/source-manifest.json', root / '01-collect/knowledge-trace.json'
                review = root / '03-analyze/knowledge-use-review.json'
                checked = capture_inputs([args.input, scan, dialogue, manifest, trace, review,
                                          root / '03-analyze/adoption-summary.json'])
                metrics = check_report(root, report_path=args.input, strict_evidence=True)
                checked.update(capture_inputs(metrics['metrics'].get('verified_sources', [])))
                collection = replay(scan, dialogue if dialogue.is_file() else None) if scan.is_file() else {}
                if (manifest.exists() or trace.exists() or review.exists() or collection.get('knowledge_actions_observed')
                        or collection.get('sidechain_calls_observed')):
                    collection['knowledge_replay'] = verify_trace(manifest, trace, scan if scan.is_file() else None,
                                                                  review if review.is_file() else None)
                    for path, digest in collection['knowledge_replay']['bindings'].items():
                        state = capture_inputs([path])
                        if state[Path(path)][4] != digest:
                            raise ValueError('知识台账校验后已变化: ' + path)
                        checked.update(state)
                check_claims(args.input.read_text(encoding='utf-8'), collection.get('knowledge_replay', {}).get('report_summary'))
                for binding in metrics['metrics'].get('source_bindings', []):
                    verify_bound_file(root, binding, '独立过程报告指标源')
                assert_unchanged(checked)
            if args.publish_only:
                check_report_feedback(args.input)
                result = read_record(args.input.parent / '04-render' / 'feedback-check.json')
                if result.get('mode') != args.mode:
                    raise ValueError('发布续传的模式与现有报告不同')
            else:
                result = finalize(args.input, mode=args.mode, checked_inputs=checked)
            outcome = deliver(args.input, skill_dir, policy, 'prd-process-analyzer', args.new_run,
                              expected_hashes=result)
            result = dict(result, publish_status=outcome['publish_status'],
                          delivery_complete=outcome['delivery_complete'], delivery=outcome)
            if collection:
                result['collection_replay'] = collection
            if metrics:
                result['metrics'] = metrics
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, DialogueCheckError) as exc:
        print('本地收尾失败: ' + str(exc), file=sys.stderr)
        return 2
    return 0 if result.get('delivery_complete', True) else 2


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())

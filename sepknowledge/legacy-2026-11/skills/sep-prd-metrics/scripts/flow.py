#!/usr/bin/env python3
"""Thin local SEP flow ledger; no model calls and no external publishing.

Idempotency/immutable-artifact checks reuse prd-finalization-metrics' record_event
contract. Content comparison is the vendored prd-process-analyzer unit algorithm.
The ledger is the only event source; metrics are derived, never user-filled.
"""
import argparse
import contextlib
import datetime as dt
import hashlib
import io
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _lib
import adoption_rate

KINDS = ('start', 'human', 'artifact', 'review', 'review-failed',
         'internal-correction', 'stage-start', 'stage-end', 'accept', 'prod-review')
STAGES = ('extract', 'design', 'draft', 'prototype', 'deliver')
REQUIRED = {'extract': ['D%d' % n for n in range(1, 6)],
            'draft': ['D%d' % n for n in range(1, 10)],
            'deliver': ['language-compliance', 'completeness']}
SECTIONS = {'extract': ['阶段1', '阶段2', '阶段3', 'Findings', 'Summary'],
            'draft': ['L0 Checks', 'L1 Checks', 'Findings', 'D7-A', 'D7-B', 'D8', 'D9', 'Summary'],
            'deliver': ['language-compliance', 'completeness', 'Findings']}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_events(prd):
    path = prd / 'process/events.jsonl'
    if not path.exists():
        return []
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    if any(not isinstance(row, dict) or not row.get('id') for row in rows):
        raise ValueError('事件账本格式错误，不能静默记零')
    if len({row['id'] for row in rows}) != len(rows):
        raise ValueError('事件账本有重复ID，须核对来源')
    return rows


def check_review(stage, draft, report):
    result = {'valid': False, 'passed': False, 'level': None,
              'unreviewed': REQUIRED[stage][:], 'reason': None}
    if not draft.is_file() or not report.is_file():
        result['reason'] = '当前稿或审核报告缺失'
        return result
    text = report.read_text()
    markers = re.findall(r'<!--\s*sep-review:\s*(.*?)\s*-->', text, re.S)
    if len(markers) != 1:
        result['reason'] = '缺少唯一独立审核元数据'
        return result
    try:
        meta = json.loads(markers[0])
        if not isinstance(meta, dict):
            raise ValueError('metadata must be an object')
        covered = meta.get('covered')
        if not isinstance(covered, list) or not all(isinstance(x, str) for x in covered):
            raise ValueError('covered must be a list of strings')
    except (ValueError, TypeError):
        result['reason'] = '审核元数据损坏'
        return result
    body = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    result['unreviewed'] = [x for x in REQUIRED[stage]
                            if x not in covered or not re.search(re.escape(x) + r'(?![0-9])', body)]
    missing_sections = [x for x in SECTIONS[stage] if x not in body]
    level = meta.get('level')
    call_id = meta.get('reviewer_call_id')
    if (meta.get('target_sha256') != digest(draft)
            or meta.get('status') != 'complete'
            or meta.get('context') != 'independent'
            or not isinstance(call_id, str) or not call_id.strip()
            or call_id in ('unknown', 'unavailable', 'placeholder')
            or result['unreviewed'] or missing_sections
            or level not in ('L0', 'L1', 'L2')):
        result['reason'] = '错稿、未完成、非独立、缺调用证据或必审内容缺失'
        return result
    result.update(valid=True, level=level, passed=level in ('L1', 'L2'),
                  reason=None if level in ('L1', 'L2') else '审核有效但未达到L1',
                  target_sha256=meta['target_sha256'], reviewer_call_id=call_id)
    return result


def record(args):
    prd = Path(args.prd_dir).resolve()
    if not args.id.strip() or not args.evidence.strip():
        raise ValueError('事件须有稳定ID和可定位证据')
    if args.kind in ('human', 'accept', 'prod-review') and args.actor != 'human':
        raise ValueError('真人互动、内容接受和产研评审只能来自真人证据')
    payload = {'id': args.id, 'kind': args.kind, 'actor': args.actor,
               'evidence': args.evidence, 'stage': args.stage,
               'category': args.category, 'response_id': args.response_id,
               'usage': json.loads(args.usage_json) if args.usage_json else None}
    rows = read_events(prd)
    payload['cycle'] = args.cycle
    if args.kind in ('review', 'review-failed'):
        attempts = [r for r in rows if r['kind'] in ('review', 'review-failed')
                    and r.get('stage') == args.stage and r.get('cycle', '1') == args.cycle]
        if len(attempts) >= 3 and not any(r['id'] == args.id for r in attempts):
            raise ValueError('本阶段本修订cycle已达3次审核上限，记录未审项并降级，不可继续重试')
    if args.artifact:
        artifact = Path(args.artifact).resolve()
        if not artifact.is_file() or not args.role:
            raise ValueError('快照须有存在的文件和版本角色')
        try:
            relative = str(artifact.relative_to(prd))
        except ValueError:
            raise ValueError('产物必须位于当前PRD目录')
        payload['artifact'] = {'source': relative, 'role': args.role,
                               'sha256': digest(artifact)}
    if args.kind == 'accept':
        if not payload.get('artifact') or args.role != 'accepted':
            raise ValueError('内容接受须同步冻结真实接受稿')
        if not any(r.get('artifact', {}).get('role') == 'first-delivery' for r in rows):
            raise ValueError('缺首次交付快照，不能倒填接受稿')
    if args.kind == 'prod-review':
        if args.decision not in ('passed', 'rejected'):
            raise ValueError('产研评审须有passed/rejected真实结论')
        payload['decision'] = args.decision
    if args.report:
        if args.stage not in REQUIRED or not args.draft:
            raise ValueError('审核事件须给阶段和当前稿')
        payload['review'] = check_review(args.stage, Path(args.draft), Path(args.report))
        payload['review']['draft'] = str(Path(args.draft).resolve().relative_to(prd))
        payload['review']['report'] = str(Path(args.report).resolve().relative_to(prd))
        if args.kind == 'review' and not payload['review']['valid']:
            raise ValueError('无效报告应记录review-failed，不能记review')
    if args.kind == 'review' and 'review' not in payload:
        raise ValueError('审核事件必须绑定实际报告和当前稿')
    key = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    old = next((r for r in rows if r['id'] == args.id), None)
    if old:
        if old.get('payload_sha256') != key:
            raise ValueError('同一事件ID内容冲突，不能覆盖历史')
        return {'status': 'unchanged', 'id': args.id}
    artifact_info = payload.get('artifact')
    if artifact_info and args.role == 'first-delivery':
        if any(r.get('artifact', {}).get('role') == 'first-delivery' for r in rows):
            raise ValueError('首次交付已冻结；修订只能记录base或accepted，不得重设首稿')
    if artifact_info:
        name = hashlib.sha256(args.id.encode()).hexdigest()[:20] + artifact.suffix
        snapshot = prd / 'process/snapshots' / name
        snapshot.parent.mkdir(parents=True, exist_ok=True)
        if snapshot.exists() and digest(snapshot) != artifact_info['sha256']:
            raise ValueError('快照路径冲突，不能覆盖')
        if not snapshot.exists():
            snapshot.write_bytes(artifact.read_bytes())
        artifact_info['snapshot'] = str(snapshot.relative_to(prd))
    payload.update(payload_sha256=key, timestamp=dt.datetime.now(dt.timezone.utc).isoformat())
    path = prd / 'process/events.jsonl'
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as handle:
        handle.write(json.dumps(payload, ensure_ascii=False) + '\n')
    return {'status': 'recorded', 'id': args.id}


def adoption(prd, rows, judgements=None):
    first = next((r.get('artifact') for r in rows
                  if r.get('artifact', {}).get('role') == 'first-delivery'), None)
    final = next((r.get('artifact') for r in reversed(rows)
                  if r['kind'] == 'accept'), None)
    result = {'text': None, 'semantic': None, 'rule_version': adoption_rate.RULE_VERSION,
              'skipped': '缺首次交付或真人接受稿'}
    if not first or not final:
        return result
    for artifact in (first, final):
        path = prd / artifact['snapshot']
        if not path.is_file() or digest(path) != artifact['sha256']:
            raise ValueError('冻结快照被修改或丢失，不能计算采纳率')
    out = prd / 'process/adoption'
    with contextlib.redirect_stdout(io.StringIO()):
        units_path = adoption_rate.compare(str(prd / first['snapshot']),
                                            str(prd / final['snapshot']), str(out))
    units = json.loads(Path(units_path).read_text())
    result.update(text=sum(u['verbatim'] for u in units['units']) / units['unit_count'],
                  units='process/adoption/adoption-units.json',
                  skipped='非逐字单元缺语义判定；主流程自动判定，非用户填比例')
    judge_path = Path(judgements) if judgements else out / 'adoption-judgements.json'
    if not any(not u['verbatim'] for u in units['units']):
        judge_path = out / 'adoption-judgements-exact.json'
        judge_path.write_text('{"judgements": []}')
    if judge_path.is_file():
        data = json.loads(judge_path.read_text())
        # Existing judgements must belong to these immutable versions, not an older acceptance.
        pair = {'initial_sha256': first['sha256'], 'final_sha256': final['sha256']}
        if judge_path.name != 'adoption-judgements-exact.json' and any(data.get(k) != v for k, v in pair.items()):
            result['skipped'] = '语义判定未绑定当前快照版本'
            return result
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                summary = adoption_rate.aggregate(units_path, str(judge_path))
            result.update(text=summary['文本采纳率'], semantic=summary['语义采纳率'], skipped=None)
        except adoption_rate.AdoptionError as exc:
            result['skipped'] = str(exc)
    return result


def refresh(prd, transcript=None, judgements=None, from_line=1, until_line=None):
    rows = read_events(prd)
    previous_path = prd / 'process/metrics.json'
    if not transcript and previous_path.is_file():
        previous = json.loads(previous_path.read_text()).get('token_scope', {})
        transcript = previous.get('file')
        if transcript:
            from_line, until_line = previous.get('from_line', 1), previous.get('until_line')
    known_human = any(r['kind'] == 'start' and r['actor'] == 'human' for r in rows)
    humans = [r for r in rows if r['kind'] == 'human' and r['actor'] == 'human']
    reviews = {}
    for row in rows:
        if row['kind'] in ('review', 'review-failed'):
            value = row.get('review') or {'valid': False, 'passed': False,
                                        'unreviewed': REQUIRED.get(row['stage'], [])}
            if value.get('valid'):
                value = check_review(row['stage'], prd / value['draft'], prd / value['report'])
            reviews[row['stage'] or 'unknown'] = value
    usage_rows = []
    if transcript:
        lines = Path(transcript).read_text().splitlines()
        usage_rows = [json.loads(x) for x in lines[from_line - 1:until_line] if x.strip()]
        source_humans = _lib.human_message_rows(usage_rows)
        start_ids = {r['id'] for r in rows if r['kind'] == 'start' and r['actor'] == 'human'}
        if any(r['id'] in start_ids for r in source_humans):
            categories = {r['id']: r.get('category') for r in humans}
            humans = [{'category': categories.get(r['id'], r['category'])} for r in source_humans
                      if r['id'] and r['id'] not in start_ids]
        else:
            known_human = False  # Cannot identify the original request; don't invent interaction totals.
    else:
        for row in rows:
            if row.get('usage'):
                usage_rows.append({'type': 'assistant', 'message':
                    {'id': row.get('response_id'), 'usage': row['usage']}})
    unique, coverage = _lib.dedupe_usage_rows(usage_rows, 'claude')
    tokens = {'input': None, 'output': None, 'cache_read': None, 'cache_creation': None}
    if unique:
        tokens = {'input': 0, 'output': 0, 'cache_read': 0, 'cache_creation': 0}
        for row in unique:
            u = row['message']['usage']
            for key, src in [('input', 'input_tokens'), ('output', 'output_tokens'),
                             ('cache_read', 'cache_read_input_tokens'),
                             ('cache_creation', 'cache_creation_input_tokens')]:
                tokens[key] += u.get(src) or 0
    stamps = [dt.datetime.fromisoformat(r['timestamp']) for r in rows]
    result = {'schema': 'sep-flow-metrics/v1', 'prd_id': prd.name,
              'human_interactions': len(humans) if known_human else None,
              'human_categories': {k: sum(r.get('category') == k for r in humans)
                    for k in ('clarification', 'correction', 'approval', 'other', 'unknown')} if known_human else None,
              'automatic_events': sum(r['actor'] == 'automatic' for r in rows),
              'review_failures': sum(r['kind'] == 'review-failed' for r in rows),
              'internal_corrections': sum(r['kind'] == 'internal-correction' for r in rows),
              'elapsed_seconds': (max(stamps) - min(stamps)).total_seconds() if len(stamps) >= 2 else None,
              'content_acceptance': any(r['kind'] == 'accept' for r in rows),
              'prod_review': next((r['decision'] for r in reversed(rows)
                                  if r['kind'] == 'prod-review'), 'not-recorded'),
              'reviews': reviews, 'tokens': tokens, 'usage_coverage': coverage,
              'artifacts': [r['artifact'] for r in rows if r.get('artifact')],
              'adoption': adoption(prd, rows, judgements),
              'measurement_note': '文本/语义采纳率不是准确率或实测省时；语义含AI逐单元判定。',
              'human_coverage': 'explicit-events' if known_human else 'missing-original-human-start',
              'token_scope': {'file': str(transcript) if transcript else None,
                              'from_line': from_line, 'until_line': until_line}}
    process = prd / 'process'
    process.mkdir(parents=True, exist_ok=True)
    (process / 'metrics.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
    start, end = '<!-- sep-flow-metrics:start -->', '<!-- sep-flow-metrics:end -->'
    block = start + '\n## 自动过程指标\n\n'
    for key in ('human_interactions', 'human_categories', 'review_failures', 'internal_corrections',
                'elapsed_seconds', 'tokens', 'usage_coverage', 'content_acceptance', 'prod_review', 'adoption'):
        block += '- %s: %s\n' % (key, json.dumps(result[key], ensure_ascii=False))
    block += '\n' + result['measurement_note'] + '\n' + end
    path = process / 'metrics.md'
    previous = path.read_text() if path.exists() else '# PRD过程指标\n'
    if start in previous and end in previous:
        previous = re.sub(re.escape(start) + r'.*?' + re.escape(end), lambda _: block, previous, flags=re.S)
    else:
        previous += '\n' + block + '\n'
    path.write_text(previous)
    return result


def completion(prd):
    """Structural completion check, not a substitute for independent business review."""
    import zipfile
    errors = []
    route_file = prd / 'process/route.json'
    if not route_file.is_file():
        return {'completed': False, 'errors': ['缺实际阶段路由记录']}
    route = json.loads(route_file.read_text())
    if (route.get('profile') not in ('return-fields', 'interaction', 'rules')
            or not isinstance(route.get('modules'), list)
            or any(not isinstance(route.get(k), bool) for k in ('design_required', 'prototype_required'))):
        errors.append('路由记录缺必要字段')
    for stage, stem in [('extract', 'clist-review'), ('draft', 'review-report')]:
        versions = list((prd / stage).glob('v[0-9]*.md'))
        versions = [p for p in versions if re.fullmatch(r'v\d+\.md', p.name)]
        if not versions:
            errors.append(stage + '未执行')
            continue
        current = max(versions, key=lambda p: int(p.stem[1:]))
        review = prd / stage / (stem + '-' + current.stem + '.md')
        result = check_review(stage, current, review)
        if not result['passed']:
            errors.append(stage + ': ' + str(result['reason']))
    final = prd / 'deliver/final.md'
    result = check_review('deliver', final, prd / 'deliver/validation-report.md')
    if not result['passed']:
        errors.append('deliver: ' + str(result['reason']))
    try:
        with zipfile.ZipFile(prd / 'deliver/final.docx') as z:
            if 'word/document.xml' not in z.namelist():
                errors.append('Word缺正文')
            if final.is_file():
                expected = set(re.findall(r'!\[[^\]]*\]\(([^)]+\.png)\)', final.read_text()))
                media = [n for n in z.namelist() if n.startswith('word/media/') and not n.endswith('/')]
                if len(media) < len(expected):
                    errors.append('Word原型嵌图不足')
    except (OSError, zipfile.BadZipFile):
        errors.append('Word缺失或损坏')
    events = read_events(prd)
    for stage, key in [('design', 'design_required'), ('prototype', 'prototype_required')]:
        if route.get(key) and not any(r['kind'] == 'stage-end' and r.get('stage') == stage for r in events):
            errors.append(stage + '需要执行但缺完成事件')
    return {'completed': not errors, 'errors': errors,
            'prod_review': '独立业务评审状态，不能由生成完成推断'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('event', 'refresh', 'check-review', 'check-completion', 'status'):
        ap = sub.add_parser(name)
        ap.add_argument('--prd-dir', required=True)
        if name == 'event':
            ap.add_argument('--id', required=True)
            ap.add_argument('--cycle', default='1', help='Stable revision cycle; do not reset file versions')
            ap.add_argument('--kind', choices=KINDS, required=True)
            ap.add_argument('--actor', choices=('human', 'assistant', 'automatic'), required=True)
            ap.add_argument('--evidence', required=True)
            ap.add_argument('--stage', choices=STAGES)
            ap.add_argument('--category', choices=('clarification', 'correction', 'approval', 'other'))
            ap.add_argument('--artifact')
            ap.add_argument('--role', choices=('base', 'first-delivery', 'accepted'))
            ap.add_argument('--response-id')
            ap.add_argument('--usage-json')
            ap.add_argument('--report')
            ap.add_argument('--draft')
            ap.add_argument('--decision', choices=('passed', 'rejected'))
        if name == 'refresh':
            ap.add_argument('--transcript')
            ap.add_argument('--judgements')
            ap.add_argument('--from-line', type=int, default=1)
            ap.add_argument('--until-line', type=int)
        if name == 'check-review':
            ap.add_argument('--stage', choices=tuple(REQUIRED), required=True)
            ap.add_argument('--draft', required=True)
            ap.add_argument('--report', required=True)
    args = parser.parse_args()
    try:
        prd = Path(args.prd_dir).resolve()
        if args.command == 'check-review':
            result = check_review(args.stage, Path(args.draft), Path(args.report))
            print(json.dumps(result, ensure_ascii=False))
            return 0 if result['passed'] else 2
        if args.command == 'check-completion':
            result = completion(prd)
            print(json.dumps(result, ensure_ascii=False))
            return 0 if result['completed'] else 2
        if args.command == 'event':
            result = record(args)
            refresh(prd)
        elif args.command == 'refresh':
            if args.from_line < 1 or (args.until_line is not None and args.until_line < args.from_line):
                raise ValueError('会话读取范围非法')
            result = refresh(prd, args.transcript, args.judgements, args.from_line, args.until_line)
        else:
            result = {'events': read_events(prd)}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, KeyError, adoption_rate.AdoptionError) as exc:
        print('SEP留痕失败: %s' % exc, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())

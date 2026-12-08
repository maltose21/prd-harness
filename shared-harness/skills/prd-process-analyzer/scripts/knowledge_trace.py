#!/usr/bin/env python3
"""Join structured retrieval calls/results from a frozen source manifest.

Manifest: {"sources": [{"path": "session.jsonl", "role": "main|subagent",
                       "from_line": 1, "until_line": 100, "sha256": "..."}]}
Relative source paths are resolved against the manifest, never the shell cwd.
Output records factual attempts/results. Semantic use requires separate review.
"""
import argparse
import hashlib
import json
from pathlib import Path

from prd_process_analyzer.retrieval import trace_records, retrieval_summary
from prd_process_analyzer.summary import _parse_ts
from prd_process_analyzer.utils import stringify_content
from artifact_io import write_outputs, capture_inputs
from sidechain import calls_and_results, agent_ids
from knowledge_report import summary_line


def verify_sidechains(manifest_path, sources, records):
    indexed = {Path(source['path']): source for source in sources}
    owners, lookups, links, assigned_agents = {}, {}, set(), set()

    def resolve_owner(path, visiting):
        if path in owners:
            return owners[path]
        source = indexed[path]
        if source['role'] == 'main':
            owners[path] = path
            return path
        parent = source.get('parent_source')
        ident = source.get('parent_tool_id')
        if not isinstance(parent, str) or not isinstance(ident, str):
            raise ValueError('子助手日志缺少可核父调用: ' + str(path))
        ancestor = (manifest_path.parent / parent).resolve()
        if ancestor not in indexed or ancestor in visiting or ancestor == path:
            raise ValueError('子助手日志未关联到本次会话: ' + str(path))
        root = resolve_owner(ancestor, visiting | {path})
        if ancestor not in lookups:
            lookups[ancestor] = calls_and_results(records[ancestor])
        calls, returns = lookups[ancestor]
        result_line, block = returns.get(ident, (0, {}))
        ids = agent_ids(block)
        if (ident not in calls or result_line <= calls[ident] or result_line != source.get('parent_result_line')
                or len(ids) != 1 or (ancestor, ident) in links):
            raise ValueError('子助手日志与冻结的父调用/返回不一致: ' + str(path))
        agent = ids.pop()
        if source.get('agent_id', agent) != agent:
            raise ValueError('子助手 ID 与委派返回不一致: ' + str(path))
        if (root, agent) in assigned_agents:
            raise ValueError('同一主会话下的子助手重复纳入: ' + str(path))
        session_ids = {root.stem, Path(indexed[root].get('origin', str(root))).stem}
        session_ids.update(row['sessionId'] for _, row in records[root] if isinstance(row.get('sessionId'), str))
        if not any(row.get('agentId') == agent and (row.get('sessionId') in session_ids
                   or row.get('parentSessionId') in session_ids) for _, row in records[path]):
            raise ValueError('子助手原始记录与本次会话或委派 ID 不一致: ' + str(path))
        cutoff = max((stamp for _, row in records[root] if (stamp := _parse_ts(row.get('timestamp'))) is not None), default=None)
        if cutoff and any((stamp := _parse_ts(row.get('timestamp'))) is not None and stamp > cutoff for _, row in records[path]):
            raise ValueError('子助手日志超出本次主会话的时间范围: ' + str(path))
        links.add((ancestor, ident))
        assigned_agents.add((root, agent))
        owners[path] = root
        return root

    for source_path in indexed:
        resolve_owner(source_path, set())


def build(manifest_path, roots=()):
    manifest_path = Path(manifest_path).resolve()
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    events, sources, seen, frozen_records, inode_keys = [], [], set(), {}, set()
    for source in manifest['sources']:
        path = Path(source['path'])
        if not path.is_absolute():
            path = manifest_path.parent / path
        path = path.resolve()
        info = path.stat()
        key = (info.st_dev, info.st_ino)
        if key in inode_keys or source.get('role') not in ('main', 'subagent'):
            raise ValueError('知识日志来源重复或角色不受支持: ' + str(path))
        inode_keys.add(key)
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if source.get('sha256') != digest:
            raise ValueError('来源缺少摘要或已变更: ' + str(path))
        lines = raw.splitlines()
        start, stop = source.get('from_line', 1), source.get('until_line', len(lines))
        if not (type(start) is int and type(stop) is int and 1 <= start <= stop <= len(lines)):
            raise ValueError('来源行范围无效: ' + str(path))
        rows, invalid_lines = [], []
        for number, line in enumerate(lines[start - 1:stop], start):
            if line.strip():
                try:
                    record = json.loads(line)
                except (ValueError, UnicodeError):
                    invalid_lines.append(number)
                    continue
                if isinstance(record, dict):
                    rows.append((number, record))
                else:
                    invalid_lines.append(number)
        frozen_records[path] = rows
        for event in trace_records(rows, path, roots):
            # Fork logs can repeat the parent's spawn message. Tool ids, never
            # matching text/token numbers, establish duplicate observation.
            key = event['id'] if not event['id'].startswith('line-') else (str(path), event['line'])
            if key in seen:
                continue
            seen.add(key)
            event['actor'] = source.get('role', 'unknown')
            events.append(event)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('整理期间来源已变更: ' + str(path))
        sources.append(dict(source, path=str(path), sha256=digest, invalid_lines=invalid_lines))
    verify_sidechains(manifest_path, sources, frozen_records)
    return {'schema': 'prd-process-analyzer/knowledge-trace/v1', 'sources': sources,
            'knowledge_roots': list(roots),
            'summary': retrieval_summary(events),
            'by_actor': {actor: retrieval_summary([e for e in events if e['actor'] == actor])
                         for actor in sorted(set(e['actor'] for e in events))},
            'events': events}


def verify_review(trace, review_path):
    """Verify that cited returns and report destinations still contain the quotes."""
    review = json.loads(Path(review_path).read_text(encoding='utf-8'))
    if review.get('schema') != 'prd-process-analyzer/knowledge-use-review/v1':
        raise ValueError('知识使用复核版本不受支持')
    items = review['items']
    events = {(e['source'], e['id']): e for e in trace['events']}
    digests = {s['path']: s['sha256'] for s in trace['sources']}
    if len({item['id'] for item in items}) != len(items):
        raise ValueError('知识使用复核ID重复')
    for item in items:
        source = item['source']
        event = events.get((source, item['tool_id']))
        if (not event or event['line'] != item['call_line'] or event.get('result_line') != item['result_line']
                or digests.get(source) != item['source_sha256'] or event['outcome'] != 'content_returned'):
            raise ValueError('知识使用复核未绑定到当前实际返回: ' + item['id'])
        raw = json.loads(Path(source).read_bytes().splitlines()[event['result_line'] - 1])
        result = next(b for b in raw['message']['content'] if b.get('tool_use_id') == event['id'])
        quote = item['fact_quote']
        if not quote.strip() or quote not in stringify_content(result.get('content')):
            raise ValueError('检索返回原文不匹配: ' + item['id'])
        destination = Path(item['destination']).read_bytes()
        line = item['destination_line']
        rows = destination.decode('utf-8').splitlines()
        if (not isinstance(line, int) or not 1 <= line <= len(rows)
                or hashlib.sha256(destination).hexdigest() != item['destination_sha256']
                or rows[line - 1] != item['destination_quote'] or not item['rationale'].strip()):
            raise ValueError('方案落点版本、定位或复核理由不一致: ' + item['id'])
    return {'status': 'quotes_and_destinations_verified', 'items': len(items),
            'limits': '核对原文与落点绑定，语义用途由复核人判断。'}


def verify_trace(manifest_path, trace_path, scan_path=None, review_path=None):
    """Rebuild a saved evidence ledger; return only paths/hashes for admission."""
    trace_path = Path(trace_path)
    saved = json.loads(trace_path.read_text(encoding='utf-8'))
    fresh = build(manifest_path, saved.get('knowledge_roots', []))
    if {key: value for key, value in saved.items() if key != 'usage_review'} != fresh:
        raise ValueError('知识检索台账与冻结调用/返回重放不一致')
    paths = [Path(manifest_path), trace_path] + [Path(item['path']) for item in fresh['sources']]
    if scan_path is not None:
        scan_path = Path(scan_path)
        scan = json.loads(scan_path.read_text(encoding='utf-8'))
        main = {(Path(item['path']).resolve(), item['from_line'], item['until_line'])
                for item in fresh['sources'] if item['role'] == 'main'}
        scanned = {((scan_path.parent / (item.get('source_path') or item['file'])).resolve(),
                    item['from_line'], item['until_line']) for item in scan['files']}
        if main != scanned:
            raise ValueError('知识查证和过程指标所选主会话范围不一致')
        paths.append(scan_path)
    reviewed = None
    if review_path is not None:
        reviewed = verify_review(fresh, review_path)
        review = json.loads(Path(review_path).read_text(encoding='utf-8'))
        paths += [Path(review_path)] + [Path(item['destination']) for item in review['items']]
    elif saved.get('usage_review'):
        raise ValueError('台账带知识用途复核声明，但缺对应原始复核文件')
    bindings = {str(path.resolve()): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    if any(bindings[item['path']] != item['sha256'] for item in fresh['sources']):
        raise ValueError('知识查证期间冻结来源变化')
    return {'status': 'replayed', 'source_count': len(fresh['sources']), 'events': len(fresh['events']),
            'use_review': reviewed, 'bindings': bindings, 'report_summary': summary_line(fresh, reviewed)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--out', type=Path)
    mode.add_argument('--verify', type=Path, help='重放验证已有台账，不写出文件')
    parser.add_argument('--knowledge-root', action='append', default=[])
    parser.add_argument('--review', type=Path, help='复核已核知识→方案落点原文和摘要')
    parser.add_argument('--scan', type=Path, help='验证知识与主会话指标使用同一范围')
    parser.add_argument('--report-summary', action='store_true', help='仅输出重放后可放入报告的统计行，需与 --verify 一起使用')
    args = parser.parse_args(argv)
    if args.verify:
        verified = verify_trace(args.manifest, args.verify, args.scan, args.review)
        print(verified['report_summary'] if args.report_summary else json.dumps(verified, ensure_ascii=False))
        return 0
    if args.report_summary:
        parser.error('--report-summary需要 --verify')
    output = args.out.resolve()
    data = build(args.manifest, args.knowledge_root)
    if args.review:
        data['usage_review'] = verify_review(data, args.review)
    if output == args.manifest.resolve() or any(output == Path(s['path']) for s in data['sources']):
        parser.error('输出不能覆盖清单或原始来源')
    inputs = [args.manifest] + [Path(source['path']) for source in data['sources']]
    if args.review:
        inputs.append(args.review)
        review = json.loads(args.review.read_text(encoding='utf-8'))
        inputs.extend(Path(item['destination']) for item in review['items'])
    expected = capture_inputs(inputs)
    if any(hashlib.sha256(Path(source['path']).read_bytes()).hexdigest() != source['sha256'] for source in data['sources']):
        raise ValueError('写入前来源已变更')
    write_outputs([(output, json.dumps(data, ensure_ascii=False, indent=2) + '\n')],
                  inputs=inputs, expected_inputs=expected)
    print(json.dumps(data['summary'], ensure_ascii=False))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError, KeyError) as exc:
        raise SystemExit('知识检索证据整理失败: ' + str(exc))

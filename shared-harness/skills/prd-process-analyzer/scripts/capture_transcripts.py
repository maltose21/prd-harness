#!/usr/bin/env python3
"""Freeze selected main transcript ranges and recover provably linked sidechains.

Input is Claude-shaped JSONL (including normalized data). Each --main takes
a file and last included line. Only native Claude adjacent sidechains can be
discovered automatically. Choose the range before executing this command.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile

from artifact_io import capture_inputs, write_outputs
from prd_process_analyzer.scanner import scan_file, summarize_scans
from prd_process_analyzer.summary import _parse_ts
from prd_process_analyzer.utils import stringify_content, tool_result_failed
from knowledge_trace import build
from sidechain import records, calls_and_results, agent_ids


def materialize(manifest_path, roots=()):
    """Resume the derived artifacts from the exact saved source ranges."""
    collect_dir = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    if manifest.get('schema') != 'prd-process-analyzer/capture/v1':
        raise ValueError('仅可续接本工具生成的冻结清单')
    sources, spawns = manifest['sources'], manifest['spawn_events']
    paths = [manifest_path] + [collect_dir / item['path'] for item in sources]
    scan_path, trace_path = collect_dir / 'scan.json', collect_dir / 'knowledge-trace.json'
    expected = capture_inputs(paths + [scan_path, trace_path])
    trace = build(manifest_path, roots)
    if any(expected[path][4] != item['sha256'] for path, item in zip(paths[1:], trace['sources'])):
        raise ValueError('冻结来源在续接期间发生变化')
    scan = summarize_scans([scan_file(str(collect_dir / item['path']), from_line=item['from_line'],
                                       until_line=item['until_line']) for item in sources if item['role'] == 'main'])
    outputs = []
    for path, data in ((scan_path, scan), (trace_path, trace)):
        if path.is_symlink():
            raise ValueError('冻结派生产物不能是符号链接: ' + str(path))
        if not path.exists():
            outputs.append((path, json.dumps(data, ensure_ascii=False, indent=2) + '\n'))
        elif json.loads(path.read_text(encoding='utf-8')) != data:
            raise ValueError('已有派生产物与当前复算不一致，保留原件: ' + str(path))
    write_outputs(outputs, inputs=paths, expected_inputs=expected)
    return {'manifest': str(manifest_path), 'main': sum(s['role'] == 'main' for s in sources),
            'subagents': sum(s['role'] == 'subagent' for s in sources),
            'uncollected_calls': [row for row in spawns if row['status'] not in ('collected', 'already_linked')]}


def capture(mains, collect_dir, roots=(), snapshot_dir=None):
    collect_dir = Path(collect_dir).absolute()
    # Retain the original data as exact bytes. By default snapshots go to a
    # per-run system temp directory (absolute paths in the manifest), so the
    # private transcript never lands in the repo; pass --snapshot-dir to keep
    # them under a chosen directory with portable relative paths instead.
    manifest_path = collect_dir / 'source-manifest.json'
    derived = [manifest_path, collect_dir / 'scan.json', collect_dir / 'knowledge-trace.json']
    if any(p.exists() or p.is_symlink() for p in derived):
        raise ValueError('目标已有采集记录；可用 --resume 重建缺失产物，或用新目录另行采集')
    expected = capture_inputs(derived)
    sources, outputs, live_slices, spawns = [], [], {}, []
    snap_root = None
    if snapshot_dir is None:
        snap_root = Path(tempfile.mkdtemp(prefix='prd-process-analyzer-snapshots-'))

    def bind(origin, raw, role, main_name, **extra):
        if snapshot_dir is None:
            target = snap_root / main_name / origin.name
        else:
            target = Path(snapshot_dir).absolute() / 'source-snapshots' / main_name / origin.name
        if target.exists() or target.is_symlink():
            raise ValueError('快照位置已有文件，请保留原件并使用新目录: ' + str(target))
        entry = dict(path=str(target), origin=str(origin), role=role, from_line=1,
                     until_line=len(raw.splitlines()), sha256=hashlib.sha256(raw).hexdigest(), **extra)
        outputs.append((target, raw))
        sources.append(entry)
        live_slices[origin] = raw
        return entry

    seen_main = set()
    for ordinal, (source, end) in enumerate(mains, 1):
        source = Path(source).resolve()
        if source in seen_main or any(source.samefile(old) for old in seen_main):
            raise ValueError('同一主会话重复选择: ' + str(source))
        seen_main.add(source)
        lines = source.read_bytes().splitlines(keepends=True)
        if not 1 <= end <= len(lines):
            raise ValueError('主会话结束行超出范围: ' + str(source))
        main_raw = b''.join(lines[:end])
        main_name = str(ordinal) + '-' + source.stem
        main = bind(source, main_raw, 'main', main_name)
        last = max((stamp for _, data in records(main_raw)
                    if (stamp := _parse_ts(data.get('timestamp'))) is not None), default=None)
        queue = [(main, main_raw)]
        seen_tools, seen_children = set(), set()
        for parent, parent_raw in queue:
            calls, returns = calls_and_results(records(parent_raw))
            for ident, call_line in calls.items():
                if ident in seen_tools:
                    continue
                seen_tools.add(ident)
                event = dict(parent=parent['path'], tool_id=ident, call_line=call_line)
                spawns.append(event)
                if ident not in returns:
                    event['status'] = 'result_missing'
                    continue
                line, block = returns[ident]
                if line <= call_line:
                    event['status'] = 'return_order_invalid'
                    continue
                event['result_line'] = line
                text = stringify_content(block.get('content'))
                agents = agent_ids(block)
                if tool_result_failed(block) or re.search(r'^Agent terminated early due to an API error', text):
                    event['execution_failed'] = True
                if len(agents) != 1:
                    event['status'] = ('failed_without_link' if event.get('execution_failed') else 'unlinked')
                    continue
                agent = agents.pop()
                child = source.parent / source.stem / 'subagents' / ('agent-' + agent + '.jsonl')
                if agent in seen_children:
                    event['status'] = 'already_linked'
                    continue
                if not child.is_file() or last is None:
                    event['status'] = 'source_missing' if not child.is_file() else 'boundary_missing'
                    continue
                child = child.resolve()
                raw = child.read_bytes()
                child_records = list(records(raw))
                if not any(row.get('agentId') == agent and
                           (row.get('sessionId') == source.stem or row.get('parentSessionId') == source.stem)
                           for _, row in child_records):
                    event['status'] = 'identity_unverified'
                    continue
                stamps = [(num, stamp) for num, row in child_records
                          if (stamp := _parse_ts(row.get('timestamp'))) is not None]
                cutoff = next((num - 1 for num, stamp in stamps if stamp > last), len(raw.splitlines()))
                if not any(num <= cutoff for num, _ in stamps):
                    event['status'] = 'no_events_in_range'
                    continue
                child_raw = b''.join(raw.splitlines(keepends=True)[:cutoff])
                entry = bind(child, child_raw, 'subagent', main_name, parent_source=parent['path'],
                             parent_tool_id=ident, parent_result_line=line)
                event.update(status='collected', child=entry['path'])
                seen_children.add(agent)
                queue.append((entry, child_raw))
    for origin, raw in live_slices.items():
        if not origin.read_bytes().startswith(raw):
            raise ValueError('冻结时原始范围发生变化: ' + str(origin))
    manifest = {'schema': 'prd-process-analyzer/capture/v1', 'sources': sources, 'spawn_events': spawns,
                'limits': '仅显式主会话范围和可关联原生子日志，未知后台记录不声称已覆盖'}
    outputs.append((manifest_path, json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'))
    write_outputs(outputs, inputs=live_slices, expected_inputs=expected)
    # Main dialogue is independent of agent prompts. The trace includes the
    # linked child records, with actor labels and original source pointers.
    return materialize(manifest_path, roots)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--main', action='append', nargs=2, metavar=('JSONL', 'END_LINE'))
    source.add_argument('--resume', action='store_true', help='沿同一目录现有冻结清单补齐缺失的派生产物')
    parser.add_argument('--out-dir', required=True, type=Path)
    parser.add_argument('--snapshot-dir', type=Path, default=None,
                        help='快照落点目录(默认系统临时区，不进仓库；传则落该目录 source-snapshots/ 下)')
    parser.add_argument('--knowledge-root', action='append', default=[])
    args = parser.parse_args()
    try:
        result = (materialize(args.out_dir.absolute() / 'source-manifest.json', args.knowledge_root) if args.resume
                  else capture([(p, int(line)) for p, line in args.main], args.out_dir, args.knowledge_root,
                               snapshot_dir=args.snapshot_dir))
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(2, '冻结采集失败: ' + str(exc) + '\n')


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    main()

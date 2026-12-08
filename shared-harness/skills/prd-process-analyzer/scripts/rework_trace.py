#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""清点阶段目录的 Markdown 版本,与 scan.json 中的文件提及交叉核对。

文件提及不是写入/纠错证明;未命中也不证明没有留痕。无扫描数据时标未知。
用法: python3 rework_trace.py <prd-dir> [--scan-json scan.json] [--out trace.json]
"""
import argparse
import json
import os
import re
import sys

STAGE_DIRS = ('extract', 'design', 'draft', 'deliver', 'regen')
VERSION_RE = re.compile(r'^(?:v(\d+)(?=$|[._-])|final(?=$|[._-])|终版(?=$|[._-]))', re.I)
HINT_KEYS = ('correction_candidates', 'human_input_events')


class TraceError(ValueError):
    pass


def load_json(path):
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError, RecursionError) as e:
        raise TraceError('读取 scan-json 失败 (%s): %s' % (path, e))
    if not isinstance(data, dict):
        raise TraceError('scan-json 顶层必须是对象')
    return data


def _line_count(path):
    with open(path, encoding='utf-8') as f:
        return sum(1 for _ in f)


def _version_key(name):
    m = VERSION_RE.match(name[:-3])
    return (0, int(m.group(1)), name) if m and m.group(1) else (1, 0, name)


def collect_versions(prd_dir):
    chain = []
    for stage in STAGE_DIRS:
        stage_dir = os.path.join(prd_dir, stage)
        if not os.path.isdir(stage_dir):
            continue
        entries = []
        for name in sorted(os.listdir(stage_dir), key=_version_key):
            path = os.path.join(stage_dir, name)
            if not name.lower().endswith('.md') or not os.path.isfile(path):
                continue
            if any(tag in name.lower() for tag in ('reasoning', 'review', 'log',
                                                   'correction', 'summary', 'report')):
                continue
            if VERSION_RE.match(name[:-3]):
                entries.append({'stage': stage, 'file': name, 'lines': _line_count(path)})
        if entries:
            chain.append({'stage': stage, 'versions': entries})
    return chain


def build_hints(scan_data):
    """读取扫描器实际字段,含 round_topics.rounds.human_opening 和工具调用路径。"""
    if not isinstance(scan_data, dict):
        raise TraceError('scan-json 顶层必须是对象')
    summary = scan_data.get('summary', scan_data)
    if not isinstance(summary, dict):
        raise TraceError('scan-json summary 必须是对象')
    parts = []
    for key in HINT_KEYS:
        values = summary.get(key, [])
        if not isinstance(values, list):
            raise TraceError('scan-json %s 必须是列表' % key)
        for item in values:
            if isinstance(item, dict):
                parts.extend(str(item[k]) for k in ('text', 'summary') if item.get(k))
    topics = summary.get('round_topics', {})
    if not isinstance(topics, dict) or not isinstance(topics.get('rounds', []), list):
        raise TraceError('scan-json round_topics.rounds 必须是列表')
    for item in topics.get('rounds', []):
        if isinstance(item, dict) and item.get('human_opening'):
            parts.append(str(item['human_opening']))
    for key in ('knowledge_accesses', 'knowledge_mentions'):
        for item in summary.get(key, []) or []:
            if isinstance(item, dict):
                parts.extend(str(item[k]) for k in ('path', 'query', 'context') if item.get(k))
    return '\n'.join(parts)


def trace(chain, hints_text):
    """优先匹配带阶段的路径;裸文件名只在版本清单全局唯一时采信。"""
    versions = [v for block in chain for v in block['versions']]
    name_counts = {}
    for v in versions:
        name_counts[v['file']] = name_counts.get(v['file'], 0) + 1
    rows = []
    for v in versions:
        rel = v['stage'] + '/' + v['file']
        qualified = re.search(r'(?<![\w.-])' + re.escape(rel) + r'(?![\w.-])', hints_text or '')
        bare = re.search(r'(?<![\w./\\-])' + re.escape(v['file']) + r'(?![\w.-])', hints_text or '')
        if hints_text is None:
            status = 'unknown'
        elif qualified:
            status = 'mentioned'
        elif bare and name_counts[v['file']] == 1:
            status = 'mentioned'
        elif bare:
            status = 'ambiguous'
        else:
            status = 'not_found'
        rows.append({**v, 'relative_path': rel, 'in_dialogue': status == 'mentioned',
                     'dialogue_status': status,
                     'matched_hint': qualified.group(0) if qualified else bare.group(0) if bare else None})
    return rows


def gaps(rows):
    by_stage = {}
    for row in rows:
        by_stage.setdefault(row['stage'], []).append(row)
    out = []
    for stage, versions in by_stage.items():
        untracked = [v for v in versions if not v['in_dialogue']]
        if len(versions) < 2 or not untracked:
            continue
        first, last = versions[0]['lines'], versions[-1]['lines']
        out.append({'stage': stage, 'version_count': len(versions),
                    'untracked': [v['file'] for v in untracked],
                    'line_delta': '%s→%s' % (first, last) if first is not None and last is not None else None,
                    'note': '该阶段有%d个版本,%d个未能与扫描线索明确匹配;需核对原始对话。'
                            '这不是AI改版未留痕或返工成本的证明。' % (len(versions), len(untracked))})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description='版本链清点及对话提及核对(候选,不判返工对错)')
    ap.add_argument('prd_dir', help='含 extract/design/draft/deliver/regen 阶段目录的 PRD 目录')
    ap.add_argument('--scan-json', help='scan_transcript.py --json 输出;没有则标未知')
    ap.add_argument('--out', help='输出 JSON 路径,Markdown 同名')
    args = ap.parse_args(argv)
    try:
        if not os.path.isdir(args.prd_dir):
            raise TraceError('PRD目录不存在: %s' % args.prd_dir)
        from pathlib import Path
        from artifact_io import capture_inputs
        def source_files():
            return sorted(p for stage in STAGE_DIRS for p in (Path(args.prd_dir) / stage).glob('*.md') if p.is_file())
        observed_sources = source_files()
        expected = capture_inputs(observed_sources + [args.scan_json])
        chain = collect_versions(args.prd_dir)
        hints = build_hints(load_json(args.scan_json)) if args.scan_json else None
        rows = trace(chain, hints)
        gap_rows = gaps(rows)
        result = {'schema': 'prd-process-analyzer/rework-trace/v2',
                  'prd_dir': os.path.abspath(args.prd_dir), 'versions': rows, 'gaps': gap_rows,
                  'scan_provided': bool(args.scan_json),
                  'note': '仅清点阶段目录中可识别的Markdown版本;其他布局须人工补清单。'
                          'in_dialogue只表示文件名在线索中被明确提及,不证明写入、纠错或返工;'
                          '未匹配/歧义/无扫描数据均须复核原始对话。'}
        out_json = args.out or os.path.join(args.prd_dir, 'process', '02-clean', 'rework-trace.json')
        out_md = os.path.splitext(out_json)[0] + '.md'
        if os.path.abspath(out_md) == os.path.abspath(out_json):
            raise TraceError('--out 应使用 JSON 路径,不能与 Markdown 输出同名')
        labels = {'mentioned': '找到文件提及(非写入证明)', 'not_found': '扫描线索未匹配',
                  'ambiguous': '同名版本,阶段不明', 'unknown': '未提供对话扫描,未知'}
        lines = ['# 版本链清点(产物侧)', '', '> ' + result['note'], '',
                 '| 阶段 | 版本 | 行数 | 对话线索 |', '|---|---|---:|---|']
        for row in rows:
            lines.append('| %s | %s | %s | %s |' % (
                row['stage'], row['file'], row['lines'], labels[row['dialogue_status']]))
        if gap_rows:
            lines.extend(['', '## 返工轨迹缺口候选(需复核,进数据边界)'])
            for g in gap_rows:
                lines.append('- %s: %s 行数%s;待核对:%s' % (
                    g['stage'], g['note'], g['line_delta'], ', '.join(g['untracked'])))
        elif not rows:
            lines.append('\n未找到可识别版本;不能据此认定无返工,需核对目录布局与产物清单。')
        else:
            lines.append('\n未发现多版本匹配缺口候选;单版本或文件提及均不证明返工轨迹完整。')
        from artifact_io import write_outputs
        if source_files() != observed_sources:
            raise TraceError('版本清点期间文件列表变化，请固定来源后重试')
        sources = [args.scan_json] + [os.path.join(args.prd_dir, row['stage'], row['file']) for row in rows]
        write_outputs([(out_json, json.dumps(result, ensure_ascii=False, indent=2)),
                       (out_md, '\n'.join(lines) + '\n')], inputs=sources,
                      protected_roots=[os.path.join(args.prd_dir, stage) for stage in STAGE_DIRS], expected_inputs=expected)
    except (OSError, ValueError, RecursionError) as e:
        sys.stderr.write('❌ 版本链清点失败: %s\n' % e)
        return 2
    print('✅ 版本链清点: %d个版本,%d个待复核缺口 → %s' % (len(rows), len(gap_rows), out_json))
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())

#!/usr/bin/env python3
"""Conservative duplicate-candidate feedback. Quality findings never hard-block.

Direct: check_prd_focus.py PRD.md [--json]
Hook:   check_prd_focus.py --hook (Write full content; Edit/Post read final disk state)
"""
import argparse
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

INTERNAL = re.compile(r'Claim Ledger|溯源记录|引用依据|引用来源|推理轨迹|迭代状态|评审记录|评审日志|生成与证据信息', re.I)
ARTIFACT = re.compile(r'(?:^|/)docs/prd/[^/]+/(?:draft/v\d+(?:\.\d+)?\.md|deliver/final\.md)$|(?:^|/)02-prd/04-main-prd\.md$')


def analyze(text):
    section, ignored_level, fenced, comment = '正文', None, False, False
    seen, groups = {}, {}
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if line.startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced:
            continue
        if comment:
            if '-->' in line:
                comment = False
            continue
        if '<!--' in line:
            if '-->' not in line:
                comment = True
            line = re.sub(r'<!--.*?-->', '', line).strip()
        heading = re.match(r'^(#{1,6})\s+(.+)', line)
        if heading:
            level, name = len(heading[1]), heading[2]
            if ignored_level is not None and level <= ignored_level:
                ignored_level = None
            if INTERNAL.search(name):
                ignored_level = level
            section = name
            continue
        if ignored_level is not None or not line or line.startswith(('>', '![')):
            continue
        if re.fullmatch(r'[| :\-]+', line):
            continue
        clean = re.sub(r'\[(?:from|ref|source|来源|已确认|代码验证)[^\]]*\]', '', line, flags=re.I)
        clean = re.sub(r'^\s*(?:[-*+]\s+|\d+[.、]\s+)', '', clean)
        # Exact text only: keep numbers, negations, object names and conditions.
        key = re.sub(r'[\s*`|]', '', unicodedata.normalize('NFKC', clean))
        if len(key) < 28 or re.fullmatch(r'[\W\d_]+', key):
            continue
        location = {'line': number, 'section': section, 'text': clean[:180]}
        if key in seen:
            group = groups.setdefault(key, [seen[key]])
            group.append(location)
        else:
            seen[key] = location
    return [{'kind': 'duplicate_candidate', 'locations': v,
             'action': '语义复核后确定唯一正文位置;保留不同条件/对象/结果或测试所需的增量,不要自动删除'}
            for v in groups.values()]


def hook_input(payload):
    data = json.loads(payload)
    if not isinstance(data, dict):
        raise ValueError('hook payload must be an object')
    tool = data.get('tool_input') or {}
    if not isinstance(tool, dict):
        raise ValueError('tool_input must be an object')
    name = tool.get('file_path') or tool.get('path') or ''
    normalized = str(name).replace('\\', '/')
    if not ARTIFACT.search(normalized):
        return None
    path = Path(name)
    if not path.is_absolute():
        path = Path(data.get('cwd') or os.environ.get('CODEX_PROJECT_DIR') or os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd()) / path
    is_post = str(data.get('hook_event_name', '')).startswith('Post')
    if not is_post and data.get('tool_name') == 'Write' and isinstance(tool.get('content'), str):
        return name, tool['content']
    if not path.is_file():
        return None
    return name, path.read_text(encoding='utf-8')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('path', nargs='?')
    ap.add_argument('--hook', action='store_true')
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args(argv)
    try:
        if args.hook:
            payload = sys.stdin.read()
            target = hook_input(payload)
            if target is None:
                return 0
            name, text = target
        else:
            if not args.path:
                ap.error('provide PRD path or --hook')
            name = args.path
            text = Path(name).read_text(encoding='utf-8')
        findings = analyze(text)
    except (OSError, ValueError) as exc:
        print('WARN: PRD重复候选检查未执行: %s' % exc, file=sys.stderr)
        return 0 if args.hook else 2
    if args.json:
        print(json.dumps({'path': name, 'findings': findings,
                          'semantic_review_required': True}, ensure_ascii=False, indent=2))
    else:
        messages = []
        for finding in findings:
            where = ' / '.join('L%d %s' % (p['line'], p['section']) for p in finding['locations'])
            messages.append('WARN(PRD重复候选,非自动判定): %s: %s\n  %s\n  %s' % (
                name, where, finding['locations'][0]['text'], finding['action']))
        if messages:
            feedback = '\n'.join(messages)
            print(feedback, file=sys.stderr)
            if args.hook:
                # Exit-0 stderr alone is not added to Claude's context.
                event = json.loads(payload).get('hook_event_name', 'PreToolUse')
                if event in ('PreToolUse', 'PostToolUse'):
                    print(json.dumps({'hookSpecificOutput': {
                        'hookEventName': event, 'additionalContext': feedback}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""读取账本: PostToolUse 记录本机实际 Read/Grep/Glob 过的路径，供清单对账。

解决的是门禁的最后一个漏洞——清单可以编：
写「口径 X | 查了 knowledge/core/card.md | 查到 | 结论 Y」而根本没打开过那个文件。
路径真实性校验只能抓「文件名是编的」，抓不到「文件真实但没读过」。

Hook: record_read.py --hook   (PostToolUse Read|Grep|Glob, stdin = hook JSON)
Dump: record_read.py --list   (看账本里有什么)

永远 exit 0——账本记录失败不该阻断任何人的工作。
"""
import json
import os
import sys
import time
from pathlib import Path

LEDGER_REL = '.prd-runtime/read-ledger.jsonl'
MAX_LINES = 5000


def project_root():
    for key in ('CLAUDE_PROJECT_DIR', 'CODEX_PROJECT_DIR', 'CLAUDE_PLUGIN_ROOT',
                'CODEX_PLUGIN_ROOT'):
        value = os.environ.get(key)
        if value and Path(value).is_dir():
            return Path(value)
    return Path.cwd()


def paths_from(payload):
    """从 hook payload 里抽出本次真实访问的路径（Read 的 file_path / Grep 的 path）。"""
    try:
        data = json.loads(payload)
    except Exception:
        return []
    if not isinstance(data, dict):
        return []
    tool_input = data.get('tool_input')
    if not isinstance(tool_input, dict):
        tool_input = data.get('toolInput')
    if not isinstance(tool_input, dict):
        return []
    found = []
    for key in ('file_path', 'filePath', 'path', 'pattern', 'notebook_path'):
        value = tool_input.get(key)
        if isinstance(value, str) and value:
            found.append(value)
    return found


def append(root, paths):
    ledger = root / LEDGER_REL
    ledger.parent.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime('%Y-%m-%dT%H:%M:%S')
    with ledger.open('a', encoding='utf-8') as handle:
        for item in paths:
            try:
                relative = str(Path(item).resolve().relative_to(root.resolve()))
            except (ValueError, OSError):
                relative = item
            handle.write(json.dumps({'at': stamp, 'path': relative},
                                    ensure_ascii=False) + '\n')
    # 账本只用于近期对账，超长就截掉前半，避免无限增长
    try:
        lines = ledger.read_text(encoding='utf-8').splitlines()
        if len(lines) > MAX_LINES:
            ledger.write_text('\n'.join(lines[-MAX_LINES // 2:]) + '\n',
                              encoding='utf-8')
    except OSError:
        pass


def load(root):
    """返回账本里出现过的路径集合（相对项目根）。"""
    ledger = root / LEDGER_REL
    if not ledger.is_file():
        return set()
    seen = set()
    for line in ledger.read_text(encoding='utf-8', errors='ignore').splitlines():
        try:
            item = json.loads(line)
        except Exception:
            continue
        path = item.get('path')
        if isinstance(path, str) and path:
            seen.add(path)
    return seen


def main():
    args = sys.argv[1:]
    root = project_root()
    if '--list' in args:
        for path in sorted(load(root)):
            print(path)
        return 0
    if '--hook' not in args:
        print(__doc__, file=sys.stderr)
        return 0
    try:
        paths = paths_from(sys.stdin.read())
        if paths:
            append(root, paths)
    except Exception as exc:  # 账本永不阻断
        print('WARN: 读取账本未记录: %s' % exc, file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())

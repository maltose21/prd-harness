#!/usr/bin/env python3
"""Create the four-stage process workspace for prd-process-analyzer."""

import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from prd_process_analyzer.workspace import ensure_workspace  # noqa: E402


USAGE = """init_process_workspace.py — 初始化 PRD 过程复盘四阶段工作区。

用法:
  python3 init_process_workspace.py <本次目录/process> [--prd-id PRD-xxxx] [--mode full|process] [--json]

会创建:
  01-collect/  02-clean/  03-analyze/  04-render/
并为每个阶段生成 README 与处理记录模板。已有文件不会被覆盖。
"""


def parse_args(argv):
    opts = {'process_dir': None, 'prd_id': None, 'as_json': False, 'mode': 'full'}
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg in ('-h', '--help'):
            print(USAGE)
            raise SystemExit(0)
        if arg == '--json':
            opts['as_json'] = True
        elif arg == '--mode':
            if index + 1 >= len(argv) or argv[index + 1] not in ('full', 'process'):
                raise SystemExit('--mode需要full或process')
            opts['mode'] = argv[index + 1]
            index += 1
        elif arg.startswith('--mode='):
            if arg.split('=', 1)[1] not in ('full', 'process'):
                raise SystemExit('--mode需要full或process')
            opts['mode'] = arg.split('=', 1)[1]
        elif arg == '--prd-id':
            if index + 1 >= len(argv):
                raise SystemExit('--prd-id 需要一个值')
            opts['prd_id'] = argv[index + 1]
            index += 1
        elif arg.startswith('--prd-id='):
            opts['prd_id'] = arg.split('=', 1)[1]
        elif arg.startswith('-'):
            raise SystemExit(f'未知参数: {arg}\n{USAGE}')
        elif opts['process_dir'] is None:
            opts['process_dir'] = arg
        else:
            raise SystemExit(f'只能指定一个 process 目录: {arg}\n{USAGE}')
        index += 1
    if not opts['process_dir']:
        raise SystemExit(USAGE)
    return opts


def main(argv=None):
    opts = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        manifest = ensure_workspace(opts['process_dir'], prd_id=opts['prd_id'], mode=opts['mode'])
    except (OSError, ValueError) as exc:
        print('工作区初始化失败: ' + str(exc), file=sys.stderr)
        return 2
    if opts['as_json']:
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
    else:
        print(f"已初始化: {manifest['process_dir']}")
        print(f"阶段: {', '.join(manifest['stages'])}")
        print(f"新建 {len(manifest['created'])} 项; 已存在 {len(manifest['existing'])} 项")
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())

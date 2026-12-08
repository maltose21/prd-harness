"""Command line interface for prd-process-analyzer transcript scanning."""

import json
import sys

from .report import print_human_report
from .scanner import scan_paths


USAGE = """scan_transcript.py — 从 Claude Code 对话 transcript(JSONL) 客观抽取"过程质量"原始信号。

用途:PRD 生成过程复盘的确定性基座。只负责"能数的先数"——真实提问调用、
真人文本消息、纠错候选、阶段标记、skill/agent 调用序列、hooks/memory 等硬信号。
归因判断(哪个根因桶)交给调用方的模型层,本脚本不做。

用法:
  python3 scan_transcript.py [--from-line N] [--until-line N] [--exclude-contamination] <file1.jsonl> [file2.jsonl ...] [--json]
  默认输出人类可读摘要;--json 输出结构化数据供程序消费。
  若 transcript 还在被后续复盘/修复对话追加,优先用 --exclude-contamination 自动截到污染前;
  单文件也可用 --until-line 截到本次 PRD 生成结束行,避免把后续复盘文本混进提问/纠错/memory/知识库计数。
  多个 transcript 一起扫时,务必优先用 --exclude-contamination:它会按每个文件自己的污染起点截断,
  避免把某个文件的 --until-line 行号误套到另一个文件。
"""


def parse_cli(argv):
    """Parse CLI flags without external dependencies."""
    opts = {
        'as_json': False,
        'from_line': 1,
        'until_line': None,
        'exclude_contamination': False,
        'files': [],
    }
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg == '--json':
            opts['as_json'] = True
        elif arg in ('--exclude-contamination', '--before-contamination'):
            opts['exclude_contamination'] = True
        elif arg in ('--from-line', '--until-line'):
            if index + 1 >= len(argv):
                raise SystemExit(f'{arg} 需要一个正整数')
            value = parse_positive_int(arg, argv[index + 1])
            key = 'from_line' if arg == '--from-line' else 'until_line'
            opts[key] = value
            index += 1
        elif arg.startswith('--from-line=') or arg.startswith('--until-line='):
            name, raw_value = arg.split('=', 1)
            value = parse_positive_int(name, raw_value)
            key = 'from_line' if name == '--from-line' else 'until_line'
            opts[key] = value
        elif arg.startswith('-'):
            raise SystemExit(f'未知参数: {arg}\n{USAGE}')
        else:
            opts['files'].append(arg)
        index += 1
    if opts['until_line'] is not None and opts['until_line'] < opts['from_line']:
        raise SystemExit('--until-line 不能小于 --from-line')
    return opts


def parse_positive_int(name, raw_value):
    """Parse positive integer CLI value with a Chinese error message."""
    try:
        value = int(raw_value)
    except ValueError:
        raise SystemExit(f'{name} 需要一个正整数')
    if value < 1:
        raise SystemExit(f'{name} 需要 >= 1')
    return value


def dump_json(payload):
    """Print JSON payload in stable UTF-8 form."""
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def run(argv):
    """Run CLI and return process exit code."""
    if any(arg in ('--help', '-h') for arg in argv):
        print(USAGE)
        return 0
    opts = parse_cli(argv)
    if not opts['files']:
        print(USAGE)
        return 1
    try:
        payload = scan_paths(
            opts['files'], from_line=opts['from_line'], until_line=opts['until_line'],
            exclude_contamination=opts['exclude_contamination'])
    except (OSError, ValueError) as exc:
        print('扫描失败: %s' % exc, file=sys.stderr)
        return 2
    for result in payload['files']:
        d = result['scan_diagnostics']
        if d['malformed_lines'] or d['non_object_lines'] or d['unsupported_message_lines']:
            print('扫描不完整: %s 存在损坏或不支持的记录,见 scan_diagnostics;'
                  '计数仅覆盖已识别部分' % result['file'], file=sys.stderr)
    if payload['summary'].get('conversion_warnings'):
        print('转换口径边界见 summary.conversion_warnings；缺失usage/时间及未适配工具不得解释为实测0。', file=sys.stderr)
    if opts['as_json']:
        dump_json(payload)
    else:
        print_human_report(payload)
    return 0


def main():
    """Console script entry point."""
    sys.exit(run(sys.argv[1:]))

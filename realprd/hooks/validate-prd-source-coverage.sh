#!/usr/bin/env bash
# Source-coverage feedback: Hook stays advisory; --strict <file> exits 2 on failure.
# This checks traceability form, not whether the source supports the business claim.
set -uo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
. "$SCRIPT_DIR/lib-hook-input.sh"
strict=0
json_output=0
explicit=""
for arg in "$@"; do
  case "$arg" in
    --strict) strict=1 ;;
    --json) json_output=1 ;;
    *) explicit="$arg" ;;
  esac
done
if [ -n "$explicit" ]; then
  FILE_PATH="$explicit"
else
  payload="$(hook_read_stdin)"
  FILE_PATH="$(hook_extract_file_path "$payload" "${CLAUDE_FILE_PATH:-}")"
fi
READ_PATH="$(hook_resolve_file_path "$FILE_PATH")"
KIND=""
if hook_is_prd_draft_artifact_path "$FILE_PATH"; then
  KIND="draft"
elif hook_is_prd_design_feature_list_artifact_path "$FILE_PATH"; then
  KIND="design"
fi
# Non-PRD Hook calls and reasoning sidecars remain silent, but explicit strict
# calls must never treat not-applicable or unreadable targets as a successful check.
if [ -z "$KIND" ] && [ "$strict" -eq 0 ]; then exit 0; fi
python3 - "$READ_PATH" "$KIND" "$json_output" <<'PY'
from pathlib import Path
import json
import re
import sys
import unicodedata

path, kind, as_json = sys.argv[1:]
result = dict(file=path, kind=kind, status="failed", total=0, missing_lines=[], errors=[])
source_re = re.compile(r"\[(?:from|来源|推测):\s*([^\]\s][^\]]*)\]", re.I)
confirm_re = re.compile(r"⚠️?\s*\[需确认:\s*产品\]")
list_re = re.compile(r"^\s*(?:[-*+]\s+|\d+[.)、]\s*|>\s*)")
heading_re = re.compile(r"^\s*(#{1,6})\s+(.+)")
section_re = re.compile(r"功能|验收|非功能|性能|可用性要求|业务规则|需求内容")

def annotated(text):
    return bool(source_re.search(text) or confirm_re.search(text))

def source_cell(text):
    text = text.strip()
    if annotated(text):
        return True
    # Ordinary pointers such as 'BRD §2.1' work in a dedicated source column.
    # Empty annotations and placeholders must not become pointers just by being text.
    return bool(text and text.lower() not in {"-", "—", "/", "无", "待确认", "未确认", "待补充", "tbd", "n/a"}
                and not re.search(r"\[(?:from|来源|推测):", text, re.I))

def cells(text):
    return [part.strip() for part in re.split(r"(?<!\\)\|", text.strip().strip('|'))]

def separator(text):
    return '|' in text and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells(text))

def add(number, text, source=None):
    result['total'] += 1
    if not annotated(text) and not (source is not None and source_cell(source)):
        result['missing_lines'].append(number)

try:
    if not kind:
        raise ValueError('目标不适用：严格检查要求 draft 或 design feature list，不检查阅读稿/分析附稿')
    text = Path(path).read_text(encoding='utf-8')
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'[​-‏⁠﻿]', '', text)
    # Preserve original line numbers while removing internal analysis.
    text = re.sub(r'<!--\s*@reasoning\b.*?-->', lambda m: '\n' * m.group().count('\n'), text, flags=re.S)
    if re.search(r'<!--\s*@reasoning\b', text):
        raise ValueError('未闭合的 @reasoning 注释')
    lines = text.splitlines()
    active = False
    sections = 0
    fence = None
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        number = i + 1
        fence_match = re.match(r'^\s*(`{3,}|~{3,})', line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            i += 1
            continue
        if fence:
            i += 1
            continue
        heading = heading_re.match(line)
        if heading:
            if len(heading.group(1)) <= 2:
                title = re.sub(r'^\d+(?:\.\d+)*\.?\s*', '', heading.group(2))
                active = bool(re.match(r'功能点清单', title)) if kind == 'design' else bool(section_re.search(title))
                sections += int(active)
            i += 1
            continue
        if not active or not stripped or stripped == '---' or stripped.startswith('<!--'):
            i += 1
            continue
        if stripped.startswith('|'):
            header = cells(line)
            if i + 1 < len(lines) and separator(lines[i + 1]):
                if len(cells(lines[i + 1])) != len(header):
                    raise ValueError(f'文件行 {number}: 表头与分隔列数不一致')
                source_index = next((j for j, cell in enumerate(header) if cell.strip('*` ') in {'来源', '依据', '需求来源', '规则来源', '溯源'}), None)
                i += 2
                while i < len(lines) and lines[i].strip().startswith('|'):
                    # Adjacent Markdown tables can start without a blank line.
                    if i + 1 < len(lines) and separator(lines[i + 1]):
                        break
                    row = cells(lines[i])
                    if len(row) != len(header):
                        raise ValueError(f'文件行 {i + 1}: 表格数据列数与表头不一致')
                    add(i + 1, lines[i], row[source_index] if source_index is not None else None)
                    i += 1
                continue
            if separator(line):
                raise ValueError(f'文件行 {number}: 表格分隔行缺少表头')
            add(number, line)
            i += 1
            continue
        # One logical bullet/paragraph may wrap. A source belongs to this item,
        # never to siblings or to an entire section through a final source line.
        if annotated(stripped) and not list_re.match(line) and source_re.sub('', confirm_re.sub('', stripped)).strip() == '':
            i += 1
            continue
        parts = [line]
        is_list = bool(list_re.match(line))
        i += 1
        while i < len(lines):
            next_line = lines[i]
            next_text = next_line.strip()
            if (not next_text or heading_re.match(next_line) or list_re.match(next_line)
                    or re.match(r'^(?:\*\*)?(?:用户场景|业务规则|处理规则|边界|异常|规则|条件|返回信息|返回结果|输出信息|输出结果|展示信息|业务信息|业务结果|关键输出|验收标准|非功能)[^:]{0,8}:', next_text)
                    or next_text.startswith(('|', '```', '~~~', '<!--')) or next_text == '---'):
                break
            if is_list and not (next_line[:1].isspace() or annotated(next_text)):
                break
            parts.append(next_line)
            i += 1
        add(number, '\n'.join(parts))
    if fence:
        raise ValueError('未闭合的代码块')
    if not sections or not result['total']:
        raise ValueError('未识别到应检查的功能/验收/性能正文条目')
    if not result['missing_lines']:
        result['status'] = 'passed'
except (OSError, UnicodeError, ValueError) as exc:
    result['errors'].append(str(exc))

if as_json == '1':
    print(json.dumps(result, ensure_ascii=False))
elif result['errors']:
    print('溯源标注检查：未完成。' + '；'.join(result['errors']))
elif result['missing_lines']:
    label = '功能点条目' if kind == 'design' else '规则/条件'
    missing = ','.join(map(str, result['missing_lines']))
    print(f"溯源标注检查：共 {result['total']} 条{label}，{len(result['missing_lines'])} 条缺少标注（文件行 {missing}）。请补全 [from:xxx]、[推测:基于X推,未验证] 或标记 ⚠️ [需确认:产品]。")
else:
    print(f"溯源标注检查：✅ 全部 {result['total']} 条已标注。")
raise SystemExit(0 if result['status'] == 'passed' else 2)
PY
rc=$?
if [ "$strict" -eq 1 ]; then
  [ "$rc" -eq 0 ] && exit 0
  exit 2
fi
exit 0

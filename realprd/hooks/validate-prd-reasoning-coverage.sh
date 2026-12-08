#!/usr/bin/env bash
# Soft deterministic @reasoning coverage feedback for draft PRDs and design feature lists.
# Runs after Write/Edit. Exit 0 always: this is advisory, not a hard gate.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=/dev/null
. "$SCRIPT_DIR/lib-hook-input.sh"

payload="$(hook_read_stdin)"
FILE_PATH="${CLAUDE_FILE_PATH:-${1:-}}"
FILE_PATH="$(hook_extract_file_path "$payload" "$FILE_PATH")"
READ_PATH="$(hook_resolve_file_path "$FILE_PATH")"

KIND=""
if hook_is_prd_draft_artifact_path "$FILE_PATH"; then
  KIND="draft"
elif hook_is_prd_design_feature_list_artifact_path "$FILE_PATH"; then
  KIND="design"
fi

if [ -z "$KIND" ]; then
  exit 0
fi

if [ ! -f "$READ_PATH" ]; then
  exit 0
fi

python3 - "$READ_PATH" "$KIND" <<'PY'
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

path = Path(sys.argv[1])
kind = sys.argv[2]
try:
    raw_content = path.read_text(errors="ignore")
except OSError:
    raise SystemExit(0)

content = unicodedata.normalize("NFKC", raw_content)
hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
content = "".join(ch for ch in content if ch not in hidden)


def section(text: str, heading_pattern: str) -> str:
    start = re.search(heading_pattern, text, flags=re.MULTILINE)
    if not start:
        return ""
    next_heading = re.search(r"^## (?!#)", text[start.end():], flags=re.MULTILINE)
    end = start.end() + next_heading.start() if next_heading else len(text)
    return text[start.end():end]


def has_closed_reasoning(text: str) -> bool:
    return re.search(r"<!--\s*@reasoning\b.*?-->", text, flags=re.S) is not None


def trailing_reasoning_block(text: str) -> str | None:
    matches = list(re.finditer(r"<!--\s*@reasoning\b.*?-->", text, flags=re.S))
    if not matches:
        return None
    after = text[matches[-1].end() :]
    if not re.search(r"\S", after):
        return matches[-1].group(0)
    return None


def leading_reasoning_block(text: str) -> str | None:
    match = re.match(r"\s*(<!--\s*@reasoning\b.*?-->)", text, flags=re.S)
    return match.group(1) if match else None


def reasoning_can_belong_to_feature(block: str, feature_no: str) -> bool:
    mentioned_features = set(re.findall(r"(?<!\d)3\.(\d+)(?!\d)", block))
    return not mentioned_features or feature_no in mentioned_features


warnings: list[str] = []
required_reasoning_fields = ("decision", "why", "alt-rejected", "trade-off", "confidence")

for block_index, match in enumerate(re.finditer(r"<!--\s*@reasoning\b(.*?)-->", content, flags=re.S), start=1):
    body = match.group(1)
    missing_fields = [
        field
        for field in required_reasoning_fields
        if not re.search(rf"^\s*{re.escape(field)}\s*:", body, flags=re.M)
    ]
    if missing_fields:
        line_no = content.count("\n", 0, match.start()) + 1
        warnings.append(
            f"@reasoning 第 {block_index} 块（约第 {line_no} 行）：缺固定字段 {', '.join(missing_fields)}"
        )

if kind == "design":
    feature_list = section(content, r"^## 功能点清单\s*$")
    feature_rows = [
        line
        for line in feature_list.splitlines()
        if re.match(r"^\s*\|", line)
        and not re.match(r"^\s*\|\s*[-:]+", line)
        and not re.match(r"^\s*\|\s*(#|功能点)", line)
    ]
    if not feature_rows:
        warnings.append("design feature list：未识别到功能点清单表数据行，无法检查拆分决策 @reasoning")
    else:
        split_reasoning = re.search(
            r"^### 拆分决策注释.*?(?=^## |\Z)", content, flags=re.S | re.M
        )
        reasoning_scope = split_reasoning.group(0) if split_reasoning else content
        if not has_closed_reasoning(reasoning_scope):
            warnings.append("design feature list：缺拆分决策 @reasoning 注释")

    if warnings:
        print("@reasoning 覆盖检查：发现缺少决策注释的候选位置（软提醒，不阻断）：")
        for warning in warnings:
            print(f"- {warning}")
    elif feature_rows:
        print(f"@reasoning 覆盖检查：✅ 已覆盖 design feature list 的 {len(feature_rows)} 个功能点条目。")
    raise SystemExit(0)

section_06 = section(content, r"^## 0\.6([\. ]|$).*$")
if section_06:
    has_blueprint_rows = any(
        re.search(r"^\|", line) and re.search(r"3\.[0-9]+|需求类型|主拆分轴", line)
        for line in section_06.splitlines()
    )
    if has_blueprint_rows and not has_closed_reasoning(section_06):
        warnings.append("§0.6 功能点蓝图：缺拆分/类型判定 @reasoning 决策注释")

section_3 = section(content, r"^## 3([\. ]|$).*$")
headings = list(re.finditer(r"^### 3\.([0-9]+)\s*(.*)$", section_3, flags=re.MULTILINE))
if section_3 and not headings and re.search(r"\S", section_3):
    warnings.append("§3 功能需求：未识别到 ### 3.N 功能点标题，无法检查功能点 @reasoning 决策注释")
for index, heading in enumerate(headings):
    previous_end = headings[index - 1].end() if index > 0 else 0
    next_start = headings[index + 1].start() if index + 1 < len(headings) else len(section_3)
    before_heading = section_3[previous_end : heading.start()]
    feature_body = section_3[heading.end() : next_start]
    feature_no = heading.group(1)
    candidate_blocks = [
        block
        for block in (trailing_reasoning_block(before_heading), leading_reasoning_block(feature_body))
        if block is not None
    ]
    if any(reasoning_can_belong_to_feature(block, feature_no) for block in candidate_blocks):
        continue
    title = heading.group(0).strip()
    if candidate_blocks:
        warnings.append(f"§3.{feature_no} {title.replace('### ', '', 1)}：附近 @reasoning 疑似指向其他功能点，请补本功能点的决策注释")
    else:
        warnings.append(f"§3.{feature_no} {title.replace('### ', '', 1)}：缺需求类型/功能点拆分 @reasoning 决策注释")

if warnings:
    print("@reasoning 覆盖检查：发现缺少决策注释的候选位置（软提醒，不阻断）：")
    for warning in warnings:
        print(f"- {warning}")
elif section_06 or headings:
    print(f"@reasoning 覆盖检查：✅ 已覆盖 §0.6 与 {len(headings)} 个 §3.N 功能点。")

raise SystemExit(0)
PY

exit 0

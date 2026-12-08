#!/usr/bin/env bash
# Deterministic validator for module-level "需求分析必确认维度" tables.
# Validates current files on disk. Exit 0 = pass, exit 1 = structural defects.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${REALPRD_ROOT:-$(cd "$SCRIPT_DIR/.." && pwd)}"
# shellcheck source=/dev/null
. "$SCRIPT_DIR/lib-hook-input.sh"

if [ "$#" -gt 0 ]; then
  TARGETS=("$@")
else
  payload="$(hook_read_stdin)"
  TARGETS=()
  while IFS= read -r HOOK_PATH; do
    [ -n "$HOOK_PATH" ] || continue
    case "$HOOK_PATH" in
      knowledge/modules/*.md|*/knowledge/modules/*.md|knowledge/product-facts/*.md|*/knowledge/product-facts/*.md)
        TARGETS+=("$(hook_resolve_file_path "$HOOK_PATH")")
        ;;
    esac
  done < <(hook_extract_file_paths "$payload" "${CLAUDE_FILE_PATH:-}")
  if [ "${#TARGETS[@]}" -eq 0 ]; then
    if [ -n "${CLAUDE_FILE_PATH:-}" ] || [ -n "$payload" ]; then
      exit 0
    fi
    TARGETS=("$REPO_ROOT/knowledge/product-facts")
  fi
fi

python3 - "$REPO_ROOT" "${TARGETS[@]}" <<'PY'
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

repo = Path(sys.argv[1])
files = []
for value in sys.argv[2:]:
    target = Path(value)
    if not target.is_absolute():
        target = repo / target
    if target.is_file():
        files.append(target)
    else:
        files.extend(sorted(target.glob("*.md")))
files = list(dict.fromkeys(files))

module_files = [path for path in files if path.name != "global.md"]
errors: list[str] = []
summary: list[str] = []
expected_header = ["#", "维度", "可选值", "判断依据", "不确认的后果"]

for path in module_files:
    rel = path.relative_to(repo) if path.is_relative_to(repo) else path
    raw_text = path.read_text(errors="ignore")
    text = unicodedata.normalize("NFKC", raw_text)
    hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
    lines = "".join(ch for ch in text if ch not in hidden).splitlines()
    section_start = None
    for index, line in enumerate(lines):
        if line.strip() == "## 需求分析必确认维度":
            section_start = index
            break
    if section_start is None:
        errors.append(f"{rel}: 缺少 ## 需求分析必确认维度 section")
        continue

    section: list[tuple[int, str]] = []
    for line_number, line in enumerate(lines[section_start + 1 :], start=section_start + 2):
        if line.startswith("## "):
            break
        section.append((line_number, line))

    header_seen = False
    row_ids: list[str] = []
    row_prefix = None
    previous_number = 0

    for line_number, line in section:
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 1 and not cells[0]:
            continue
        if all(set(cell) <= {"-", ":", " "} for cell in cells):
            continue
        if cells == expected_header:
            header_seen = True
            continue
        if cells and cells[0] == "#":
            errors.append(f"{rel}:{line_number}: 表头必须为 {' | '.join(expected_header)}")
            continue
        if not cells or not re.fullmatch(r"[A-Z]{2,}\d+", cells[0]):
            continue

        row_id = cells[0]
        row_ids.append(row_id)
        if len(cells) != 5:
            errors.append(f"{rel}:{line_number}: {row_id} 应为 5 列，实际 {len(cells)} 列")
            continue
        for idx, value in enumerate(cells):
            if not value:
                errors.append(f"{rel}:{line_number}: {row_id} 的「{expected_header[idx]}」为空")

        match = re.fullmatch(r"([A-Z]{2,})(\d+)", row_id)
        if not match:
            errors.append(f"{rel}:{line_number}: 维度 ID 格式错误：{row_id}")
            continue
        prefix, number_text = match.groups()
        number = int(number_text)
        if row_prefix is None:
            row_prefix = prefix
        elif prefix != row_prefix:
            errors.append(f"{rel}:{line_number}: 维度 ID 前缀不一致：{row_id}，期望 {row_prefix}{number}")
        if number != previous_number + 1:
            errors.append(f"{rel}:{line_number}: 维度 ID 不连续：{row_id}，上一编号 {previous_number}")
        previous_number = number

    if not header_seen:
        errors.append(f"{rel}: 缺少标准维度表头")
    if not row_ids:
        errors.append(f"{rel}: 需求分析必确认维度表无维度行")
    else:
        summary.append(f"{rel}: {len(row_ids)} rows ({row_ids[0]}..{row_ids[-1]})")

if errors:
    print("模块维度表校验：❌ 发现结构问题")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)

print(f"模块维度表校验：✅ {len(summary)} 个模块通过")
for item in summary:
    print(f"- {item}")
PY

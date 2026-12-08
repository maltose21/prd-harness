#!/usr/bin/env bash
# Hard-block PRD writes/edits containing code/technical terms.
# Called by hooks.json PreToolUse as command type.
# Supports both legacy raw stdin + CLAUDE_FILE_PATH and Claude hook JSON payloads.
# Exit 0 = pass, Exit 2 = block.
set -euo pipefail

payload_file="$(mktemp)"
trap 'rm -f "$payload_file"' EXIT
cat > "$payload_file"

python3 - "$payload_file" "${CLAUDE_FILE_PATH:-}" <<'PY'
import json
import re
import sys
from pathlib import Path

payload_path = Path(sys.argv[1])
file_path = sys.argv[2]
raw_payload = payload_path.read_text(encoding="utf-8", errors="ignore")
content = raw_payload


def read_current(path_value):
    if not path_value:
        return None
    try:
        return Path(path_value).read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def replace_once(source, old, new):
    if not isinstance(old, str) or not isinstance(new, str) or old not in source:
        return source, False
    return source.replace(old, new, 1), True

if raw_payload.lstrip().startswith("{"):
    try:
        payload = json.loads(raw_payload)
        tool_input = payload.get("tool_input") or payload.get("input") or payload
        if isinstance(tool_input, dict):
            file_path = (
                file_path
                or tool_input.get("file_path")
                or tool_input.get("path")
                or tool_input.get("target_file")
            )
            if isinstance(tool_input.get("content"), str):
                content = tool_input["content"]
            elif isinstance(tool_input.get("new_string"), str):
                current_content = read_current(file_path)
                if current_content is not None and isinstance(tool_input.get("old_string"), str):
                    content, replaced = replace_once(current_content, tool_input.get("old_string"), tool_input["new_string"])
                    if not replaced:
                        content = current_content + "\n" + tool_input["new_string"]
                else:
                    content = tool_input["new_string"]
            elif isinstance(tool_input.get("edits"), list):
                current_content = read_current(file_path)
                if current_content is not None:
                    simulated = current_content
                    all_replaced = True
                    for edit in tool_input["edits"]:
                        if not isinstance(edit, dict):
                            continue
                        simulated, replaced = replace_once(simulated, edit.get("old_string"), edit.get("new_string", ""))
                        all_replaced = all_replaced and replaced
                    new_fragments = "\n".join(
                        edit.get("new_string", "")
                        for edit in tool_input["edits"]
                        if isinstance(edit, dict)
                    )
                    content = simulated if all_replaced else simulated + "\n" + new_fragments
                else:
                    content = "\n".join(
                        edit.get("new_string", "")
                        for edit in tool_input["edits"]
                        if isinstance(edit, dict)
                    )
    except json.JSONDecodeError:
        pass

# Only validate PRD output files.
# Pipelines write docs/prd/<id>/draft/v<n>.md and docs/prd/<id>/deliver/final.md.
# Legacy/test fixtures use docs/prd/<id>/output.md — kept for back-compat.
if not re.search(r"docs/prd/.*/(draft/v[0-9]+|deliver/final|output)\.md$", file_path or ""):
    sys.exit(0)

is_deliver_final = bool(re.search(r"docs/prd/.*/deliver/final\.md$", file_path or ""))

checks = [
    (
        "Java类名/方法名",
        re.compile(r"[A-Z][a-z]+[A-Za-z]*(Service|Strategy|Controller|Mapper|Handler|Impl|Factory|DAO)\b"),
    ),
    (
        "京豆系统Java类名",
        re.compile(r"\b(BeanWriteService|IncomeJfDomainService|ConsumeCalcService|BeanQueryService|PopBeanService|ActivityDomainService)\b"),
    ),
    ("Java DO对象", re.compile(r"[A-Z][a-z]+[A-Za-z]*DO\b")),
    (
        "HTTP状态码",
        re.compile(r"(HTTP|http|状态码|status)\s*[: ]*[0-9]{3}\b|返回\s*[0-9]{3}\b|\bHTTP [0-9]{3}\b"),
    ),
    (
        "数据库表名",
        re.compile(r"\b[a-z][a-z0-9]*_(order|account|record|log|config|info|detail|item|stock|rule|status|history|relation|plan|income)\b"),
    ),
    (
        "京豆系统数据库表名",
        re.compile(r"\b(jpos_income_log|bean_account|pop_bean_plan|activity_config)\b"),
    ),
    ("接口路径", re.compile(r"/(api|rpc)/[a-z]")),
    ("HTTP方法", re.compile(r"HTTP\s+(GET|POST|PUT|DELETE|PATCH)\b")),
]
if is_deliver_final:
    checks.append((
        "交付版来源/置信度标注",
        re.compile(
            r"\[from:[^\]]+\]|\[ref:[^\]]+\]|\[来源:[^\]]+\]|"
            r"\[(?:已确认|高置信|中置信|低置信|AI提取|代码验证|PM确认|待PM补充|待确认|三角验证|需研发确认)(?:[:：\s][^\]]*)?\]|"
            r"⚠️\s*\[(?:需确认|需验证|需研发确认)(?:[:：][^\]]+)?\]"
        ),
    ))

violations = []
lines = content.splitlines() or [content]
for label, pattern in checks:
    hits = []
    for line_number, line in enumerate(lines, 1):
        if pattern.search(line):
            hits.append(f"{line_number}:{line}")
    if hits:
        violations.append(f"❌ {label}:\n" + "\n".join(hits))

if violations:
    print("BLOCK: PRD中包含技术细节，请使用业务语言重写：\n" + "\n".join(violations), file=sys.stderr)
    sys.exit(2)

sys.exit(0)
PY

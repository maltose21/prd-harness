#!/usr/bin/env bash
# Advisory Core/Product boundary scan for knowledge files.
# Exit 0 always: /ground-check reports findings; knowledge fixes require PM confirmation.

set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KNOWLEDGE_ROOT="${KNOWLEDGE_BOUNDARY_ROOT:-${1:-$REPO_ROOT/knowledge}}"

python3 - "$KNOWLEDGE_ROOT" <<'PY'
from __future__ import annotations

import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1])
core_dir = root / "core"
focus_raw = os.environ.get("KNOWLEDGE_BOUNDARY_FOCUS", "").strip()

findings: list[str] = []

ROUTES: dict[str, tuple[str, str]] = {
    "Core 混入 PM/Product 来源": (
        "先拆分事实层，再走 /sync-core 或 /learn",
        "代码/研发文档可验证部分留 Core；PM 口径迁 Product；冲突未裁决前不改任何层",
    ),
    "Product 层直接承载代码来源": (
        "先抽 Core sync candidate，再走 /sync-core；Product 口径按证据来源另走 /learn、/distill、/intake，终版 PRD 已评审通过且上线落地才走 /harvest",
        "Product 不承载类名、接口名、[core:...] 或代码分析来源；只保留业务语言结论且需 PM 确认",
    ),
    "Product 层技术实现口径": (
        "先判断是否为代码事实：是则抽 Core sync candidate 走 /sync-core；业务口径按证据来源走 /learn、/distill、/intake 重写，终版 PRD 已评审通过且上线落地才走 /harvest",
        "Product 不把技术去重键、字段名、接口版本、锁、表或中间件当产品规则；应改为重复触发时的业务结果、用户/订单/卡等业务口径",
    ),
    "知识库陈旧命令引用": (
        "先用 /ground-check 定位影响，再按证据来源走 /learn、/distill、/intake，经用户确认后修订；终版 PRD 已评审通过且上线落地才走 /harvest",
        "知识条目不引用已下线命令；若只是历史来源名，改为可追溯来源说明，不能引导用户调用不存在的命令",
    ),
}

core_pm_re = re.compile(
    r"PM\s*(确认|纠正|口述)|产品\s*(确认|口径)|业务方\s*确认|"
    r"\[来源[:：](PM|产品|业务方|PRD|会议纪要|会议|口述)[^\]]*\]|\[PM确认\]"
)
stale_command_re = re.compile(r"(?<![A-Za-z0-9_-])(?:/)?knowledge-interview(?![A-Za-z0-9_-])")


def normalized_lines(path: Path) -> list[str]:
    text = unicodedata.normalize("NFKC", path.read_text(errors="ignore"))
    hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
    return "".join(ch for ch in text if ch not in hidden).splitlines()


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def normalize_focus(raw: str) -> str | None:
    if not raw:
        return None
    normalized = unicodedata.normalize("NFKC", raw)
    normalized = "".join(ch for ch in normalized if ch not in {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"})
    path = Path(normalized)
    if path.is_absolute():
        try:
            normalized = str(path.relative_to(root))
        except ValueError:
            try:
                normalized = str(path.relative_to(root.parent))
            except ValueError:
                normalized = str(path)
    normalized = normalized.strip().lstrip("./")
    if normalized == "knowledge":
        return None
    if normalized.startswith("knowledge/"):
        normalized = normalized[len("knowledge/") :]
    return normalized.rstrip("/") or None


focus_rel = normalize_focus(focus_raw)


def in_focus(path: Path) -> bool:
    if focus_rel is None:
        return True
    path_rel = rel(path).rstrip("/")
    return path_rel == focus_rel or path_rel.startswith(focus_rel + "/")


def add_finding(kind: str, path: Path, line_no: int, line: str) -> None:
    if not in_focus(path):
        return
    findings.append(f"⚠️ {kind}：{rel(path)}:{line_no}: {line.strip()}")


if core_dir.is_dir():
    for path in sorted(core_dir.rglob("*.md")):
        for line_no, line in enumerate(normalized_lines(path), 1):
            if core_pm_re.search(line):
                add_finding("Core 混入 PM/Product 来源", path, line_no, line)

if root.is_dir():
    for path in sorted(root.rglob("*.md")):
        if any(part.startswith("_") and part != "_meta" for part in path.relative_to(root).parts):
            continue
        for line_no, line in enumerate(normalized_lines(path), 1):
            if stale_command_re.search(line):
                add_finding("知识库陈旧命令引用", path, line_no, line)

if findings:
    scope_text = f"当前范围 {focus_rel}" if focus_rel else "全库"
    print(f"知识边界检查：发现 Core/Product 来源、技术口径或陈旧命令引用风险（{scope_text}，advisory，不自动修改）。")
    print("建议：先用 /ground-check 汇总影响；Core 事实通过 /sync-core 复核；Product 口径按证据来源通过 /learn、/distill、/intake 沉淀并重写为业务语言，只有终版 PRD 已评审通过且上线落地才走 /harvest；冲突以 Core 为当前事实并标待确认。所有修复均需用户确认后写入。")
    summary = Counter()
    for finding in findings:
        match = re.match(r"^[⚠️❌]+\s*([^：]+)：", finding)
        summary[match.group(1) if match else "其他"] += 1
    summary_text = "；".join(f"{name} {count}" for name, count in sorted(summary.items()))
    print(f"汇总：共 {len(findings)} 项；{summary_text}")
    print("告警分流：")
    for name in sorted(summary):
        route, boundary = ROUTES.get(name, ("/ground-check 人工裁决", "先确认来源和所属层；报告阶段不写知识文件"))
        print(f"- {name}（{summary[name]} 项）→ {route}；{boundary}")
    print("\n".join(findings))
else:
    scope_text = f"当前范围 {focus_rel}" if focus_rel else "全库"
    print(f"知识边界检查：✅ 未发现 Core/Product 来源、技术口径或陈旧命令引用风险（{scope_text}）。")
PY

exit 0

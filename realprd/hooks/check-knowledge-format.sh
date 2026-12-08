#!/usr/bin/env bash
# Advisory knowledge format health scan.
# Exit 0 always: /ground-check reports findings; knowledge fixes require PM confirmation.

set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KNOWLEDGE_ROOT="${KNOWLEDGE_FORMAT_ROOT:-${1:-$REPO_ROOT/knowledge}}"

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
modules_dir = root / "modules"
product_facts_dir = root / "product-facts"
focus_raw = os.environ.get("KNOWLEDGE_FORMAT_FOCUS", "").strip()

findings: list[str] = []

ROUTES: dict[str, tuple[str, str]] = {
    "Core 标题格式": ("/sync-core", "按代码/研发文档证据重建 Core 标题与结构；不得用 PM 口述补 Core"),
    "Core 元数据": ("/sync-core", "补齐代码/研发文档来源与更新时间；只有实际同步后才刷新 freshness/index"),
    "Product 全局标题": ("/learn 或 /intake", "需 PM 确认产品全局口径；仅写 Product/domain，不改 Core"),
    "Product 全局格式": ("/learn 或 /intake", "需 PM 确认缺失章节内容；不能自动补事实"),
    "Product 模块标题": ("按证据来源走 /learn、/distill、/intake；终版 PRD 已评审通过且上线落地才走 /harvest", "需 PM/原始材料/外部对话或上线终版 PRD 确认模块口径；仅写 Product/domain"),
    "Product 模块章节": ("按证据来源走 /learn、/distill、/intake；终版 PRD 已评审通过且上线落地才走 /harvest", "可补结构，但章节事实必须有 PM/原始材料/外部对话或上线终版 PRD 来源"),
    "Product 规则来源": ("按证据来源走 /learn、/distill、/intake；终版 PRD 已评审通过且上线落地才走 /harvest", "逐条补 [来源:xxx]；无法确认则保留待确认，不得编造来源"),
    "Product 历史坑": ("/learn 或 /intake", "历史坑必须来自 PM 纠正、复盘或明确材料，不足时追问"),
    "Core/Product 配对": ("先判缺失层，再走 /sync-core 或 Product 写入命令", "缺 Core 走 /sync-core；缺 Product 按证据来源走 /learn、/distill、/intake，终版 PRD 已评审通过且上线落地才走 /harvest"),
    "文件完整性": ("先判缺失层，再走 owning command", "缺目录/缺文件不自动创建；先确认模块仍有效及所属层"),
}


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


def focus_slug() -> str | None:
    if focus_rel is None:
        return None
    match = re.match(r"^(?:core|modules|product-facts)/([A-Za-z0-9_-]+)\.md$", focus_rel)
    if match and match.group(1) != "global":
        return match.group(1)
    return None


def add_path_finding(kind: str, path: Path, detail: str) -> None:
    if in_focus(path):
        findings.append(f"⚠️ {kind}：{rel(path)}: {detail}")


def add_path_line_finding(kind: str, path: Path, line_number: int, detail: str) -> None:
    if in_focus(path):
        findings.append(f"⚠️ {kind}：{rel(path)}:{line_number}: {detail}")


def add_global_finding(message: str, related_slug: str | None = None) -> None:
    if focus_rel is None or focus_rel == "modules/global.md" or (related_slug and related_slug == focus_slug()):
        findings.append(message)


def read_lines(path: Path) -> list[str]:
    text = unicodedata.normalize("NFKC", path.read_text(errors="ignore"))
    hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
    return "".join(ch for ch in text if ch not in hidden).splitlines()


def headings(lines: list[str]) -> set[str]:
    result: set[str] = set()
    for line in lines:
        match = re.match(r"^##\s+(.+?)\s*$", line)
        if match:
            result.add(match.group(1).strip())
    return result


def has_heading(available: set[str], expected: str) -> bool:
    return any(item == expected or item.startswith(expected + "（") for item in available)


def section_lines(lines: list[str], section_name: str) -> list[tuple[int, str]]:
    start_index: int | None = None
    for index, line in enumerate(lines):
        if re.match(rf"^##\s+{re.escape(section_name)}(?:\s|（|$)", line):
            start_index = index
            break
    if start_index is None:
        return []

    section: list[tuple[int, str]] = []
    for line_number, line in enumerate(lines[start_index + 1 :], start=start_index + 2):
        if line.startswith("## "):
            break
        section.append((line_number, line))
    return section


def count_substantive_items(section: list[tuple[int, str]]) -> int:
    count = 0
    for _, line in section:
        stripped = line.strip()
        if re.match(r"^(?:[-*]|\d+[.)、])\s+", stripped):
            count += 1
    return count


def has_valid_source_marker(text: str) -> bool:
    return bool(re.search(r"\[来源[:：]\s*[^\]\s][^\]]*\]", text))


def parse_module_slugs(global_path: Path) -> set[str]:
    if not global_path.is_file():
        return set()
    slugs: set[str] = set()
    for line in read_lines(global_path):
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) >= 2 and cells[1] != "slug" and re.fullmatch(r"[a-z][a-z-]+", cells[1]):
            slugs.add(cells[1])
    return slugs


def scan_core() -> None:
    if not core_dir.is_dir():
        add_global_finding("❌ 文件完整性：缺少 core/ 目录")
        return

    for path in sorted(core_dir.rglob("*.md")):
        lines = read_lines(path)
        title = next((line.strip() for line in lines if line.strip()), "")
        is_aggregate = "_aggregate" in path.parts
        is_aggregate_readme = is_aggregate and path.name == "README.md"
        if not (re.match(r"^# Core 知识[:：]", title) or title.startswith("# Core 横切聚合")):
            add_path_finding("Core 标题格式", path, "首行应以 # Core 知识： 或 # Core 横切聚合 开头")

        if is_aggregate_readme:
            continue

        top_text = "\n".join(lines[:12])
        source_ok = re.search(r"^>\s*来源[:：][^\S\r\n]*\S", top_text, flags=re.M) or (is_aggregate and "横切派生自" in top_text)
        if not source_ok:
            add_path_finding("Core 元数据", path, "缺少可回溯来源行（> 来源： 或横切派生说明）")
        if not re.search(r"^>\s*最后更新[:：][^\S\r\n]*\d{4}-\d{2}-\d{2}", top_text, flags=re.M):
            add_path_finding("Core 元数据", path, "缺少 > 最后更新：YYYY-MM-DD")


def scan_product_global() -> None:
    global_path = modules_dir / "global.md"
    if not global_path.is_file():
        add_global_finding("❌ 文件完整性：缺少 modules/global.md")
        return

    lines = read_lines(global_path)
    title = next((line.strip() for line in lines if line.strip()), "")
    if not re.match(r"^# 产品认知[:：]", title):
        add_path_finding("Product 全局标题", global_path, "首行应以 # 产品认知： 开头")

    required = ["定位与边界", "核心概念", "不可违反原则", "模块地图", "关键历史决策"]
    available = headings(lines)
    for item in required:
        if not has_heading(available, item):
            add_path_finding("Product 全局格式", global_path, f"缺少 ## {item}")


def scan_product_modules() -> None:
    if not product_facts_dir.is_dir():
        add_global_finding("❌ 文件完整性：缺少 product-facts/ 目录")
        return

    required_sections = ["模块概述", "上下游依赖", "需求分析必确认维度", "待定事项"]
    recommended_sections = ["业务规则", "业务流程", "历史坑与已排除方案"]
    for path in sorted(product_facts_dir.rglob("*.md")):
        if path.name == "global.md":
            continue
        lines = read_lines(path)
        title = next((line.strip() for line in lines if line.strip()), "")
        if not re.match(r"^# 模块认知[:：]", title):
            add_path_finding("Product 模块标题", path, "首行应以 # 模块认知： 开头")

        available = headings(lines)
        for item in required_sections:
            if not has_heading(available, item):
                add_path_finding("Product 模块章节", path, f"缺少 ## {item}")
        for item in recommended_sections:
            if not has_heading(available, item):
                add_path_finding("Product 模块章节", path, f"建议补齐 ## {item}，否则 /ground-check 难以判断规则、流程、历史坑完整性")

        business_rules = section_lines(lines, "业务规则")
        for line_number, line in business_rules:
            stripped = line.strip()
            if re.match(r"^(?:[-*]|\d+[.)、])\s+", stripped) and not has_valid_source_marker(stripped):
                snippet = stripped[:80]
                add_path_line_finding("Product 规则来源", path, line_number, f"{snippet} 缺少 [来源:xxx] 标注")

        history = section_lines(lines, "历史坑与已排除方案")
        if history and count_substantive_items(history) < 2:
            add_path_finding("Product 历史坑", path, "历史坑与已排除方案少于 2 条")


def scan_pairing() -> None:
    if not modules_dir.is_dir() or not product_facts_dir.is_dir() or not core_dir.is_dir():
        return

    declared_modules = parse_module_slugs(modules_dir / "global.md")
    module_files = {path.stem for path in product_facts_dir.glob("*.md") if path.name != "global.md"}
    core_files = {path.stem for path in core_dir.glob("*.md") if path.name != "global.md"}

    for slug in sorted(declared_modules - module_files):
        add_global_finding(f"❌ 文件完整性：modules/global.md 声明 {slug}，但缺少 product-facts/{slug}.md", slug)
    for slug in sorted(declared_modules - core_files):
        add_global_finding(f"❌ 文件完整性：modules/global.md 声明 {slug}，但缺少 core/{slug}.md", slug)
    for slug in sorted(module_files - core_files):
        add_global_finding(f"❌ Core/Product 配对：缺少 core/{slug}.md（对应 product-facts/{slug}.md）", slug)
    for slug in sorted(core_files - module_files):
        add_global_finding(f"⚠️ Core/Product 配对：缺少 product-facts/{slug}.md（对应 core/{slug}.md）", slug)


scan_core()
scan_product_global()
scan_product_modules()
scan_pairing()

if findings:
    scope_text = f"当前范围 {focus_rel}" if focus_rel else "全库"
    print(f"知识格式检查：发现知识库格式/完整性风险（{scope_text}，advisory，不自动修改）。")
    print("建议：先用 /ground-check 汇总影响；Core 事实走 /sync-core；Product 口径按证据来源走 /learn、/distill、/intake，只有终版 PRD 已评审通过且上线落地才走 /harvest，均需用户确认后写入。")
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
    print(f"知识格式检查：✅ 未发现知识库格式/完整性风险（{scope_text}）。")
PY

exit 0

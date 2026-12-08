#!/usr/bin/env bash
# Deterministic SessionStart knowledge readiness + freshness check.
# Advisory only: prints concise status and always exits 0.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${REALPRD_ROOT:-$(cd "$SCRIPT_DIR/.." && pwd)}"
TODAY="${REALPRD_TODAY:-$(date +%F)}"

python3 - "$REPO_ROOT" "$TODAY" <<'PY'
from __future__ import annotations

import re
import sys
from datetime import datetime
from pathlib import Path

repo = Path(sys.argv[1])
today = datetime.strptime(sys.argv[2], "%Y-%m-%d").date()

core_global = repo / "knowledge/core/global.md"
product_global = repo / "knowledge/modules/global.md"
index_file = repo / "knowledge/index.md"
freshness_file = repo / "knowledge/_meta/freshness.yaml"

commands = "/ask、/extract、/design、/draft、/deliver、/distill、/learn、/intake、/ground-check、/harvest、/sync-core"

if core_global.is_file() and product_global.is_file():
    print(f"卡中台知识库已就绪（双层架构：core=代码真相，modules=产品认知）。可用命令：{commands}。")
else:
    missing = []
    if not core_global.is_file():
        missing.append("knowledge/core/global.md")
    if not product_global.is_file():
        missing.append("knowledge/modules/global.md")
    print("⚠️ 知识库未就绪：缺少 " + "、".join(missing) + "。建议先运行 /distill 初始化。")

ai_extract_count = 0
knowledge_root = repo / "knowledge"
# Only count fact-bearing knowledge assets. Process/template documents may
# mention confidence labels as examples; counting those creates noisy startup
# warnings that do not correspond to unconfirmed business knowledge.
fact_roots = ["core", "modules", "domain", "judgment-cards", "code-context"]
if knowledge_root.is_dir():
    for root_name in fact_roots:
        fact_root = knowledge_root / root_name
        if not fact_root.exists():
            continue
        for path in fact_root.rglob("*.md"):
            if any(part in {"prd-archive", "customer-qa", "competitors", "meetings"} for part in path.parts):
                continue
            try:
                ai_extract_count += path.read_text(errors="ignore").count("[AI提取]")
            except OSError:
                pass
if ai_extract_count:
    print(f"⚠️ 知识库中仍有 {ai_extract_count} 处 [AI提取] 未确认标记，请优先核对。")

if not index_file.is_file():
    print("⚠️ 知识新鲜度告警：缺少 knowledge/index.md，无法计算知识源 TTL。")
    raise SystemExit(0)

# Keep TTL mapping intentionally small and explicit. freshness.yaml is the
# product-facing state-machine source; when it records a fresh last_confirmed
# date, that confirmation overrides index.md's older extraction date for Core
# freshness checks without rewriting the historical "last update" timestamp.
def ttl_days(source: str, layer: str, ttl_label: str) -> int | None:
    text = f"{source} {layer} {ttl_label}"
    if "不过期" in text or ttl_label.strip() in {"—", "-"}:
        return None
    if "随core" in text:
        return 30
    if "180" in text or "business_rules" in text or "learned_rules" in text:
        return 180
    if "90" in text:
        return 90
    if "30" in text or layer == "Core" or "Core" in source or "产品认知" in source or "代码" in source or "研发" in source:
        return 30
    return None

def parse_core_confirmation(path: Path) -> str | None:
    if not path.is_file():
        return None

    modules_started = False
    current = None
    modules = {}
    for raw in path.read_text(errors="ignore").splitlines():
        if re.match(r"^modules:\s*$", raw):
            modules_started = True
            continue
        if not modules_started:
            continue
        if raw and not raw.startswith(" ") and not raw.startswith("#"):
            break
        module_match = re.match(r"^  ([A-Za-z0-9_-]+):\s*$", raw)
        if module_match:
            current = module_match.group(1)
            modules[current] = {}
            continue
        field_match = re.match(r"^    ([A-Za-z0-9_-]+):\s*\"?([^\"]+)\"?\s*$", raw)
        if current and field_match:
            modules[current][field_match.group(1)] = field_match.group(2).strip()

    if not modules or any(info.get("status") != "fresh" for info in modules.values()):
        return None

    confirmed_dates = [info.get("last_confirmed") for info in modules.values() if info.get("last_confirmed")]
    if len(confirmed_dates) != len(modules):
        return None
    return min(confirmed_dates)

core_confirmed = parse_core_confirmation(freshness_file)
core_confirmed_sources = {"Core 代码知识", "Core 横切聚合", "代码知识索引", "研发技术文档"}

rows = []
for line in index_file.read_text(errors="ignore").splitlines():
    if not line.startswith("|"):
        continue
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    if len(cells) < 6 or cells[0] in {"知识源", "--------"} or set(cells[0]) == {"-"}:
        continue
    source, layer, _count, last_update, ttl_label, status = cells[:6]
    rows.append((source, layer, last_update, ttl_label, status))

expired = []
expired_core = False
expired_product = False
empty_sources = []
for source, layer, last_update, ttl_label, status in rows:
    if last_update in {"", "—", "-"}:
        if "空" in status or "待导入" in status:
            empty_sources.append(source)
        continue
    days = ttl_days(source, layer, ttl_label)
    if days is None:
        continue
    effective_update = core_confirmed if source in core_confirmed_sources and core_confirmed else last_update
    match = re.search(r"\d{4}-\d{2}-\d{2}", effective_update)
    if not match:
        continue
    updated = datetime.strptime(match.group(0), "%Y-%m-%d").date()
    age = (today - updated).days
    if age > days:
        expired.append(f"{source}（{updated.isoformat()}，{age}天，TTL {days}天）")
        if layer == "Core" or "Core" in source or "代码" in source or "研发" in source:
            expired_core = True
        else:
            expired_product = True

if expired:
    advice = "建议运行 /ground-check 检查。"
    if expired_core and expired_product:
        advice = "建议运行 /ground-check 检查；Core 层优先运行 /sync-core，Product 层请 PM 复核。"
    elif expired_core:
        advice = "建议运行 /ground-check 检查；Core 层优先运行 /sync-core。"
    elif expired_product:
        advice = "建议运行 /ground-check 检查；Product 层请 PM 复核，或按证据来源通过 /learn、/distill、/intake 补充已确认事实。"
    print("⚠️ 知识新鲜度告警：以下知识源可能已过期：" + "；".join(expired) + "。" + advice)
else:
    print("✅ 知识库全部在保鲜期内。")

if empty_sources:
    print("ℹ️ 待导入知识源：" + "、".join(empty_sources) + "。")

# Judgment-card staleness (freshness.yaml judgment_cards ttl = 30d or code_ref_change).
# Surface at session start so "判真新增前回源码复核" is visible before analysis,
# not only via postwrite or a manual /ground-check run.
import datetime, re as _re
_jc_root = repo / "knowledge" / "judgment-cards"
if _jc_root.is_dir():
    _today = datetime.date.today()
    _stale = []
    for _p in sorted(_jc_root.glob("*.md")):
        if _p.name == "README.md":
            continue
        _text = _p.read_text(errors="ignore")
        _m = _re.search(r"^last_verified:\s*['\"]?(\d{4}-\d{2}-\d{2})", _text, _re.M)
        if _m:
            try:
                _age = (_today - datetime.date.fromisoformat(_m.group(1))).days
                if _age > 30:
                    _stale.append(f"{_p.stem}（{_m.group(1)}，{_age} 天未复核）")
            except ValueError:
                pass
    if _stale:
        print("⚠️ 判断卡超 30 天未复核（判『真新增』前建议回源码核对，勿直接信卡）："
              + "；".join(_stale) + "。复核后更新 last_verified；校验器：hooks/validate-card-schema.sh。")

if freshness_file.is_file():
    if core_confirmed:
        print(f"📎 Core 新鲜度按 freshness.yaml last_confirmed={core_confirmed} 续期确认；index.md 保留 last_sync/最后更新日期。")
    print("📎 TTL 来源：knowledge/_meta/freshness.yaml；状态台账：knowledge/index.md。")
PY

exit 0

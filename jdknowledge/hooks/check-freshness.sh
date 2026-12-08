#!/usr/bin/env bash
# Freshness TTL 检查（freshness.yaml 声明的脚本，2026-09-29 补建）
# 规则：system_facts 各规则的 last_verified 按 TTL 比对，超期条目列复查清单。
# TTL（freshness.yaml）：code 30d；TRD-批次N（代码验证口径）90d；business_rule 90d。
# 用法: bash hooks/check-freshness.sh
# 输出: 超期条目 TSV（repo<TAB>rule_id<TAB>last_verified<TAB>超期天数<TAB>source）
# 退出码: 0=有/无超期都正常返回（超期不是错误，是复查信号）
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INDEX="$REPO_ROOT/knowledge/_index/cards.json"

if [ ! -f "$INDEX" ]; then
  echo "index missing, building..." >&2
  bash "$REPO_ROOT/hooks/build-card-index.sh" >&2
fi



python3 - "$INDEX" <<PY
import json
import sys
from datetime import date
from pathlib import Path

index_path = sys.argv[1]
today = date.today()

data = json.loads(Path(index_path).read_text(encoding="utf-8"))
rules = [c for c in data["cards"] if c["type"] in ("rule", "enum")]  # E枚举同属代码事实, 一并查TTL

# route_index 层 TTL（freshness.yaml: route_index 90d）——超期提示复查
import yaml
route_stale = []
try:
    ri = yaml.safe_load(open("product-prd-framework/00_global/route_index.yaml", encoding="utf-8")) or {}
    for e in ri.get("entries", []):
        lr = e.get("last_reviewed_at", "")
        if lr:
            try:
                d2 = date.fromisoformat(str(lr))
                if (today - d2).days > 90:
                    route_stale.append(f"{e.get('route_id')} last_reviewed={lr}")
            except ValueError:
                pass
except FileNotFoundError:
    pass
if route_stale:
    print(f"⚠️ route_index {len(route_stale)} 条超 90d 未复查:")
    for r in route_stale: print(f"  - {r}")

TTL_CODE = 30      # freshness.yaml: code_fact 30d
TTL_TRD = 90       # trd_verified / business_rule 90d

stale = []
for c in rules:
    lv = c.get("last_verified", "")
    if not lv:
        continue
    try:
        d = date.fromisoformat(lv)
    except ValueError:
        continue
    days = (today - d).days
    ttl = TTL_TRD if str(c.get("source", "")).startswith("TRD") else TTL_CODE
    over = days - ttl
    if over > 0:
        stale.append((over, c))

stale.sort(key=lambda t: t[0], reverse=True)

if not stale:
    print(f"✅ 全部 {len(rules)} 条规则在 TTL 内（code≤{TTL_CODE}d, TRD≤{TTL_TRD}d）")
    raise SystemExit(0)

print(f"⚠️ {len(stale)} 条规则超 TTL，需复查（按超期天数降序）:")
print("repo\trule_id\tlast_verified\t超期天数\tsource")
for over, c in stale:
    print(f"{c['repo']}\t{c['id']}\t{c['last_verified']}\t{over}\t{c.get('source','')}")
PY

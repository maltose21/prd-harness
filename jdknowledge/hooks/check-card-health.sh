#!/usr/bin/env bash
# cards.json 卡片健康校验：domain 全非空、source 全非空、rule 卡 code_anchor 覆盖、id 唯一。
# 用法: bash hooks/check-card-health.sh  退出码 0=健康; 1=异常
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
python3 << 'PYEOF'
import json, sys
from pathlib import Path
d = json.loads(Path("knowledge/_index/cards.json").read_text(encoding="utf-8"))
cards = d["cards"]
errs = []
if d.get("count") != len(cards):
    errs.append(f"count 字段 {d.get('count')} ≠ 实际 {len(cards)}")
empty_domain = sum(1 for c in cards if not c.get("domain"))
if empty_domain:
    errs.append(f"{empty_domain} 卡 domain 为空（registry 解析坏）")
empty_source = sum(1 for c in cards if c["type"] in ("rule", "enum", "section") and not c.get("source"))
if empty_source:
    errs.append(f"{empty_source} 卡 source 为空")
rules = [c for c in cards if c["type"] == "rule"]
no_anchor = [c["id"] for c in rules if not c.get("code_anchor")]
if no_anchor:
    errs.append(f"{len(no_anchor)} 规则卡缺 code_anchor: {no_anchor[:3]}")
ids = [c["id"] for c in cards]
if len(ids) != len(set(ids)):
    errs.append("卡 id 重复")
if d.get("generated_at", "") < "2000-01-01":
    errs.append("generated_at 缺失")
if errs:
    for e in errs: print("❌", e)
    sys.exit(1)
print(f"✅ 卡片健康：{len(cards)} 卡，domain/source 100%，rule code_anchor 100%，id 唯一")
PYEOF

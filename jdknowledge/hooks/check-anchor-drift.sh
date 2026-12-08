#!/usr/bin/env bash
# README 登记锚点 ↔ 正文规则行锚点 漂移校验。
# 用法: bash hooks/check-anchor-drift.sh  退出码 0=零漂移; 1=有漂移
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
python3 << 'PYEOF'
import re, sys
from pathlib import Path
ID_RE = re.compile(r"^\[([A-Za-z0-9_.\-]+)-(R\d+)\]$")
ra, ba = {}, {}
PLACEHOLDER = re.compile(r"^\[无代码锚点")
for readme in Path("applications").glob("*/system_facts/README.md"):
    repo = readme.parent.parent.name
    for line in readme.read_text().splitlines():
        cols = [c.strip() for c in line.split("|")]
        if len(cols) >= 6 and ID_RE.match(cols[1] or "") and not PLACEHOLDER.match(cols[4]):
            rid = f"{repo}-{ID_RE.match(cols[1]).group(2)}"
            ra[rid] = cols[4]  # ID|规则名|文件|锚点|日期 → cols[4]=锚点（显式"无代码锚点"占位豁免）
for f in Path("applications").glob("*/system_facts/*.md"):
    if f.name == "README.md": continue
    repo = f.parent.parent.name
    for line in f.read_text().splitlines():
        m = re.match(r"^-\s*\[([A-Za-z0-9_.\-]+)-(R\d+)\]\s*`([^`]+)`", line)
        if m: ba[f"{repo}-{m.group(2)}"] = m.group(3)
drift = [(k, ra[k], ba[k]) for k in ra if k in ba and ra[k] != ba[k]]
if drift:
    for k, a, b in drift:
        print(f"❌ {k}\n   README: {a}\n   正文:   {b}")
    sys.exit(1)
print(f"✅ README↔正文锚点零漂移（{len(ra)} 登记 / {len(ba)} 正文）")
PYEOF

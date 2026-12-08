#!/usr/bin/env bash
# 校验 engine/skills/*/SKILL.md 引用的本仓文件路径全部存在（断链=引用不存在的文件）。
# 用法: bash hooks/check-skill-refs.sh  退出码 0=无断链; 1=有断链
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
python3 << 'PYEOF'
import re, os, sys
from pathlib import Path
pat = re.compile(r'`?((?:product-prd-framework|applications|capability-map|docs/prd-sources|docs/training|knowledge|hooks|engine/skills|commands)/[A-Za-z0-9_./<>{}-]+\.(?:md|yaml|sh|json))`?')
miss = []
for f in Path('engine/skills').glob('*/SKILL.md'):
    for m in pat.finditer(f.read_text()):
        p = m.group(1)
        if '<' in p or '{' in p:
            continue
        if not os.path.exists(p):
            miss.append((str(f), p))
if miss:
    for f, p in miss:
        print(f"❌ {f} → {p}")
    sys.exit(1)
print("✅ 24 skill 路径引用无断链")
PYEOF

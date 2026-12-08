#!/usr/bin/env bash
# Current knowledge-loader routing and dual-channel read contract.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 - "$ROOT" <<'PY'
import json
import sys
from pathlib import Path
root = Path(sys.argv[1])
text = (root/'skills/card-knowledge-loader/SKILL.md').read_text()
for phrase in [
    'knowledge/index.md', 'knowledge/modules/global.md',
    'knowledge/product-prd-framework/03_domain_packs/<模块>/',
    'knowledge/domain/cross-module-rules.md', 'hooks/query-cards.sh',
    'hooks/kb-v2.sh', '旧 ', 'query-cards.sh', ' 继续用于旧 ID、代码符号和原文行区间定位',
    'prd_flow.py read', 'process/source-lookup-record.md',
]:
    assert phrase in text, phrase
for rel in [
    'knowledge/index.md', 'knowledge/modules/global.md',
    'knowledge/domain/cross-module-rules.md', 'knowledge/KB_V2.md',
    'knowledge/_index/cards.json', 'knowledge/index.json', 'knowledge/slot-map.json',
]:
    path = root/rel
    assert path.is_file(), path
    if path.suffix == '.json':
        json.loads(path.read_text())
print('PASS: loader module routing, dual KB channels and evidence read-back')
PY

#!/usr/bin/env bash
# Test: knowledge/index.md status table matches file reality and TTL/freshness state.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0
FAIL=0

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: knowledge index consistency ==="

check "filled file-list paths exist" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
index = (root / 'knowledge/index.md').read_text(errors='ignore')
in_files = False
missing = []
for line in index.splitlines():
    if line.startswith('### 文件清单'):
        in_files = True
        continue
    if in_files and line.startswith('### '):
        break
    if not (in_files and line.startswith('|')):
        continue
    cells = [cell.strip() for cell in line.strip('|').split('|')]
    if len(cells) < 4 or cells[0] == '文件' or set(cells[0]) <= {'-', ' '}:
        continue
    _name, path, _layer, status = cells[:4]
    if '✅' not in status:
        continue
    clean_path = path.split(' ')[0]
    target = root / clean_path
    exists = target.is_dir() if clean_path.endswith('/') else target.exists()
    if not exists:
        missing.append(path)
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "module file rows cover modules/global source table" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
source = root / 'knowledge/modules/global.md'
index = (root / 'knowledge/index.md').read_text(errors='ignore')
slugs = []
in_table = False
for line in source.read_text(errors='ignore').splitlines():
    if line.startswith('| 模块（域名） |'):
        in_table = True
        continue
    if in_table and line.startswith('|'):
        cells = [cell.strip() for cell in line.strip('|').split('|')]
        if len(cells) >= 4 and not set(cells[0]) <= {'-', ' '}:
            slugs.append(cells[1])
    elif in_table and slugs:
        break
missing = []
for slug in slugs:
    for prefix in ('knowledge/core/', 'knowledge/product-facts/'):
        path = f'{prefix}{slug}.md'
        if path not in index:
            missing.append(path)
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "reality-grounding and judgment cards are indexed" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
index = (root / 'knowledge/index.md').read_text(errors='ignore')
required = [
    'knowledge/process/reality-grounding.md',
    'knowledge/judgment-cards/README.md',
]
required.extend(
    str(path.relative_to(root))
    for path in sorted((root / 'knowledge/judgment-cards').glob('*.md'))
    if path.name != 'README.md'
)
missing = [path for path in required if path not in index]
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "process templates and metadata files are indexed" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
index = (root / 'knowledge/index.md').read_text(errors='ignore')
required = []
for folder in ('knowledge/process', 'knowledge/templates', 'knowledge/_meta'):
    required.extend(
        str(path.relative_to(root))
        for path in sorted((root / folder).glob('*'))
        if path.is_file()
    )
missing = [path for path in required if path not in index]
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "judgment card status count matches files" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
index = (root / 'knowledge/index.md').read_text(errors='ignore')
card_count = len([p for p in (root / 'knowledge/judgment-cards').glob('*.md') if p.name != 'README.md'])
rows = []
for line in index.splitlines():
    if not line.startswith('|'):
        continue
    cells = [cell.strip() for cell in line.strip('|').split('|')]
    if len(cells) >= 6 and cells[0] == '判断卡':
        rows.append(cells)
if len(rows) != 1:
    print(f'expected exactly one 判断卡 status row, found {len(rows)}')
    raise SystemExit(1)
if f'{card_count} 卡' not in rows[0][2]:
    print(f'判断卡 count row={rows[0][2]!r}, actual={card_count}')
    raise SystemExit(1)
PY"

check "status table file counts match repository" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
index = (root / 'knowledge/index.md').read_text(errors='ignore')

rows = {}
for line in index.splitlines():
    if not line.startswith('|'):
        continue
    cells = [cell.strip() for cell in line.strip('|').split('|')]
    if len(cells) >= 6 and cells[0] not in {'知识源'} and not set(cells[0]) <= {'-', ' '}:
        rows[cells[0]] = cells[2]

expected_counts = {
    'Core 代码知识': len(list((root / 'knowledge/core').glob('*.md'))),
    '产品认知知识库': (1 if (root / 'knowledge/modules/global.md').exists() else 0) + len(list((root / 'knowledge/product-facts').glob('*.md'))),
    '流程规则库': len([path for path in (root / 'knowledge/process').glob('*') if path.is_file()]),
    'PRD 模板': len([path for path in (root / 'knowledge/templates').glob('*') if path.is_file()]),
    '知识元数据': len([path for path in (root / 'knowledge/_meta').glob('*') if path.is_file()]),
}
errors = []
for source, expected in expected_counts.items():
    value = rows.get(source, '')
    match = re.search(r'(\d+)\s*文件', value)
    if not match or int(match.group(1)) != expected:
        errors.append(f'{source}: index={value!r}, actual={expected} 文件')
if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
PY"

check "freshness ttl covers process and judgment layers" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
freshness = (root / 'knowledge/_meta/freshness.yaml').read_text(errors='ignore')
missing = []
for key in ('process_rules', 'reality_grounding', 'judgment_cards'):
    if not re.search(rf'^  {re.escape(key)}:', freshness, flags=re.M):
        missing.append(key)
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "source registry covers all indexed layers" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
index = (root / 'knowledge/index.md').read_text(errors='ignore')
registry = (root / 'knowledge/_meta/source-registry.yaml').read_text(errors='ignore')

indexed_layers = set()
in_files = False
for line in index.splitlines():
    if line.startswith('### 文件清单'):
        in_files = True
        continue
    if in_files and line.startswith('### '):
        break
    if not (in_files and line.startswith('|')):
        continue
    cells = [cell.strip() for cell in line.strip('|').split('|')]
    if len(cells) >= 4 and cells[0] not in {'文件'} and not set(cells[0]) <= {'-', ' '}:
        layer = cells[2].lower()
        if layer not in {'—', '-'}:
            indexed_layers.add(layer)

registered_layers = set(re.findall(r'^  - layer:\s*([a-z_]+)\s*$', registry, flags=re.M))
missing = sorted(indexed_layers - registered_layers)
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "source registry has process and judgment source types" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
registry = (root / 'knowledge/_meta/source-registry.yaml').read_text(errors='ignore')
missing = []
for source_type in ('process_rule', 'judgment_card'):
    if not re.search(rf'^  - type:\s*{source_type}\s*$', registry, flags=re.M):
        missing.append(source_type)
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"

check "expired unconfirmed sources are not marked valid" "python3 - <<'PY'
from pathlib import Path
from datetime import datetime
import re

root = Path('$SCRIPT_DIR')
today = datetime.strptime('2026-08-16', '%Y-%m-%d').date()
index = (root / 'knowledge/index.md').read_text(errors='ignore')
confirmed_core = {'Core 代码知识', 'Core 横切聚合', '代码知识索引', '研发技术文档'}
errors = []
for line in index.splitlines():
    if not line.startswith('|'):
        continue
    cells = [cell.strip() for cell in line.strip('|').split('|')]
    if len(cells) < 6 or cells[0] == '知识源' or set(cells[0]) <= {'-', ' '}:
        continue
    source, _layer, _count, last_update, ttl_label, status = cells[:6]
    if source in confirmed_core or '不过期' in ttl_label or ttl_label in {'—', '-'} or last_update in {'—', '-'}:
        continue
    ttl = 180 if '180' in ttl_label else 90 if '90' in ttl_label else 30 if '30' in ttl_label else None
    if ttl is None:
        continue
    match = re.search(r'\d{4}-\d{2}-\d{2}', last_update)
    if not match:
        continue
    age = (today - datetime.strptime(match.group(0), '%Y-%m-%d').date()).days
    if age > ttl and '✅ 有效' in status:
        errors.append(f'{source} is {age}d old (TTL {ttl}) but status={status}')
if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
PY"

check "product stale review action is listed" "grep -q '复核产品认知知识库' '$SCRIPT_DIR/knowledge/index.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

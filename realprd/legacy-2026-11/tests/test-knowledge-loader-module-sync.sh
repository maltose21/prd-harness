#!/usr/bin/env bash
# Test: card-knowledge-loader module detection table keeps module/keyword sync with modules/global
# while loading Product knowledge from product-prd-framework domain packs.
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

echo "=== Test Suite: knowledge-loader module sync ==="

echo ""
echo "--- Module table consistency ---"
check "loader module table matches modules/global modules and domain-pack Product paths" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
source = root / 'knowledge/modules/global.md'
loader = root / 'skills/card-knowledge-loader/SKILL.md'


def rows(path):
    parsed = []
    in_table = False
    for raw in path.read_text(errors='ignore').splitlines():
        line = raw.strip()
        if line.startswith('|') and '|' in line[1:]:
            cells = [cell.strip() for cell in line.strip('|').split('|')]
            if not cells or cells[0] in {'模块（域名）', 'Module'} or set(cells[0]) <= {'-'}:
                in_table = True
                continue
            if in_table and len(cells) >= 4:
                parsed.append(cells[:4])
        elif in_table and parsed:
            break
    return parsed

source_rows = rows(source)
loader_rows = rows(loader)
source_map = {
    module: {
        'slug': slug,
        'product': f'knowledge/product-prd-framework/03_domain_packs/{slug}/',
        'core': f'knowledge/core/{slug}.md',
        'keywords': keywords,
    }
    for module, slug, product, keywords in source_rows
}
loader_map = {
    module: {
        'core': core,
        'product': product,
        'keywords': keywords,
    }
    for module, core, product, keywords in loader_rows
}

errors = []
if set(source_map) != set(loader_map):
    errors.append(f'module set differs: source={sorted(source_map)} loader={sorted(loader_map)}')

for module in sorted(set(source_map) & set(loader_map)):
    src = source_map[module]
    got = loader_map[module]
    for key in ('core', 'product', 'keywords'):
        if got[key] != src[key]:
            errors.append(f'{module} {key}: loader={got[key]!r} source={src[key]!r}')
    for file_key in ('core', 'product'):
        path = root / src[file_key]
        exists = path.is_dir() if file_key == 'product' else path.is_file()
        if not exists:
            errors.append(f'{module} missing file: {src[file_key]}')

if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
PY"

check "modules/global declares single source" "grep -q '单一真相源' '$SCRIPT_DIR/knowledge/modules/global.md'"
check "loader warns not to edit table independently" "grep -q '勿在此独立增删模块' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "loader loads cross-module rules for multi-module needs" "grep -q 'knowledge/domain/cross-module-rules.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'matched modules ≥ 2' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "loader exposes process single truth files for PRD phases" "grep -q 'knowledge/process/requirements-dimensions.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/process/requirement-analysis-spines.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/process/requirement-type-spines.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/domain/thinking-factors.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "loader exposes draft writer-reviewer contract files" "grep -q 'knowledge/process/writer-step-checklist.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/process/thinking-model-checklist.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/process/thinking-model-grading.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/process/prd-quality-standard.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "loader output reports cross-module and process rules" "grep -q '跨模块规则：' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q '流程规则：' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"

echo ""
echo "--- Progressive disclosure (L0 index → L1 section reads) ---"
check "L0 card index exists and is valid JSON with line/end_line" "python3 - <<'PY'
import json
from pathlib import Path
p = Path('$SCRIPT_DIR/knowledge/_index/cards.json')
d = json.loads(p.read_text())
assert d.get('schema_version') == 1, 'schema_version'
cards = d['cards']
assert len(cards) > 200, 'expected 200+ entries'
for c in cards:
    assert 'path' in c and 'line' in c, 'missing path/line'
    assert 'end_line' in c and c['end_line'] >= c['line'], 'missing/bad end_line: %s' % c.get('id')
judg = [c for c in cards if c.get('type') == 'judgment']
assert judg and all(c.get('id') and '-' in c['id'] for c in judg), 'judgment cards must carry frontmatter ids'
PY"
check "loader documents L0 index first step with fallback" "grep -q '_index/cards.json' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q '回退' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "loader documents offset/limit section reads" "grep -q 'offset=line' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "loader stays read-only (no Bash in allowed tools)" "! grep -q '\"Bash\"' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "query-cards hook exists and executes" "bash '$SCRIPT_DIR/hooks/query-cards.sh' 推档位 >/dev/null 2>&1"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

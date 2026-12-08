#!/usr/bin/env bash
# Test suite for scope-filter boundary and no-auto-write rules.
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

echo "=== Test Suite: scope-filter rules ==="

check "scope-filter only filters product questions" "grep -Fq 'I ONLY filter \`[产品]\` tagged questions' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md' && grep -Fq 'Other tags pass through unchanged' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md'"
check "scope-filter preserves boundary declarations" "grep -Fq 'boundary_declaration' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md' && grep -Fq '显式划界' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md'"
check "scope-filter has no write tool" "grep -Fq 'allowed-tools: [\"Read\", \"Grep\"]' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md'"
check "scope-filter logging is suggestion-only" "grep -Fq 'return a log suggestion for audit only' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md' && grep -Fq 'do **not** write or ask the caller to write' '$SCRIPT_DIR/skills/card-scope-filter/SKILL.md'"
check "extract keeps filter log in session output" "grep -Fq '写入本次 extract 输出的审计区' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md' && grep -Fq 'scope-filter-log' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md' && grep -Fq '待用户明确确认后再作为元数据更新处理' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md'"
check "draft keeps filter log in review log" "grep -Fq '写入本次 draft 的 review-log.md' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md' && grep -Fq 'scope-filter-log' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md' && grep -Fq '待用户明确确认后再作为元数据更新处理' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md'"
check "active pipelines do not auto append scope-filter log" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
bad = []
tick = chr(96)
phrases = [
    '将过滤记录追加到 ' + tick + 'knowledge/_meta/scope-filter-log.md' + tick,
    'append a summary to ' + tick + 'knowledge/_meta/scope-filter-log.md' + tick,
]
for rel in ['skills/card-extract-pipeline/SKILL.md', 'skills/card-draft-pipeline/SKILL.md', 'skills/card-scope-filter/SKILL.md']:
    text = (root / rel).read_text(errors='ignore')
    for phrase in phrases:
        if phrase in text:
            bad.append(f'{rel}: {phrase}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "sample PRD outputs do not claim auto append" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
tick = chr(96)
bad = []
patterns = [
    '已追加至 ' + tick + 'knowledge/_meta/scope-filter-log.md' + tick,
    '已追加到 ' + tick + 'knowledge/_meta/scope-filter-log.md' + tick,
]
for path in sorted((root / 'docs' / 'prd').rglob('*.md')):
    text = path.read_text(errors='ignore')
    for pattern in patterns:
        if pattern in text:
            bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

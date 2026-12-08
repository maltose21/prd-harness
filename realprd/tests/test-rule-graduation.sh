#!/usr/bin/env bash
# Test: rule-graduation skill structure and wiring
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

echo "=== Test Suite: rule-graduation ==="

echo ""
echo "--- Skill file ---"
check "SKILL.md exists" "test -f $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"
check "has frontmatter" "head -1 $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md | grep -q '^---'"
check "name is rule-graduation" "grep -q 'name: card-rule-graduation' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"

echo ""
echo "--- Four levels defined ---"
check "has Level 0 (memory)" "grep -q 'Level 0' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"
check "has Level 1 (learned-rules)" "grep -q 'Level 1' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"
check "has Level 2 (rules/)" "grep -q 'Level 2' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"
check "has Level 3 (AGENTS/CLAUDE)" "grep -q 'Level 3: AGENTS.md / CLAUDE.md' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"

echo ""
echo "--- Graduation thresholds ---"
check "memory->learned threshold is 2+" "grep -q '2+' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"
check "learned->rules threshold is 3+" "grep -q '3+\|≥ 3' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"
check "rules->project rules requires PM" "grep -q 'PM.*主动' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md && grep -q '同步追加到 AGENTS.md / CLAUDE.md' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"

echo ""
echo "--- PM confirmation required ---"
check "every level needs PM confirmation" "grep -q '每级晋升都需 PM 确认' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-graduation/SKILL.md"

echo ""
echo "--- Wiring in rule-learning ---"
check "rule-learning references graduation" "grep -q '晋升' $SCRIPT_DIR/legacy-2026-11/skills/card-rule-learning/SKILL.md"

echo ""
echo "--- Wiring in /learn command ---"
check "/learn references graduation" "grep -q '晋升' $SCRIPT_DIR/commands/learn.md"

echo ""
echo "--- Goal in knowledge-harvest ---"
check "harvest has goal definition" "grep -q 'Goal' $SCRIPT_DIR/skills/card-knowledge-harvest/SKILL.md"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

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
RULE_GRADUATION="$SCRIPT_DIR/domains/finance/skills/sep-rule-graduation/SKILL.md"
check "SKILL.md exists" "test -f $RULE_GRADUATION"
check "has frontmatter" "head -1 $RULE_GRADUATION | grep -q '^---'"
check "name is rule-graduation" "grep -q 'name: sep-rule-graduation' $RULE_GRADUATION"

echo ""
echo "--- Four levels defined ---"
check "has Level 0 (memory)" "grep -q 'Level 0' $RULE_GRADUATION"
check "has Level 1 (learned-rules)" "grep -q 'Level 1' $RULE_GRADUATION"
check "has Level 2 (rules/)" "grep -q 'Level 2' $RULE_GRADUATION"
check "has Level 3 (AGENTS/CLAUDE)" "grep -q 'Level 3: AGENTS.md/CLAUDE.md' $RULE_GRADUATION"

echo ""
echo "--- Graduation thresholds ---"
check "memory->learned threshold is 2+" "grep -q '2+' $RULE_GRADUATION"
check "learned->rules threshold is 3+" "grep -q '3+\|≥ 3' $RULE_GRADUATION"
check "rules->AGENTS/CLAUDE requires PM" "grep -q 'PM.*主动' $RULE_GRADUATION"
check "rules->AGENTS/CLAUDE stays synced" "grep -q '保持两文件一致' $RULE_GRADUATION"

echo ""
echo "--- PM confirmation required ---"
check "every level needs PM confirmation" "grep -q '每级晋升都需 PM 确认' $RULE_GRADUATION"

echo ""
echo "--- Wiring in rule-learning ---"
check "rule-learning references graduation" "grep -q '晋升' $SCRIPT_DIR/domains/finance/skills/sep-rule-learning/SKILL.md"

echo ""
echo "--- Wiring in /learn command ---"
check "/learn references graduation" "grep -q '晋升' $SCRIPT_DIR/domains/finance/commands/learn.md"

echo ""
echo "--- Goal in knowledge-harvest ---"
check "harvest has goal definition" "grep -q 'Goal' $SCRIPT_DIR/domains/finance/skills/sep-knowledge-harvest/SKILL.md"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

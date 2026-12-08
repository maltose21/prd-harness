#!/usr/bin/env bash
# Test: implicit association (关联触发) mechanism structure and wiring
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

echo "=== Test Suite: implicit-association ==="

echo ""
echo "--- learned-rules.md format ---"
check "learned-rules.md exists" "test -f $SCRIPT_DIR/domains/finance/knowledge/learned-rules.md"
check "has association format comment" "grep -q '关联触发规则格式' $SCRIPT_DIR/domains/finance/knowledge/learned-rules.md"
check "format has 触发概念 field" "grep -q '触发概念' $SCRIPT_DIR/domains/finance/knowledge/learned-rules.md"
check "format has 必须关联 field" "grep -q '必须关联' $SCRIPT_DIR/domains/finance/knowledge/learned-rules.md"

echo ""
echo "--- jdbean-rule-learning skill ---"
check "rule-learning has 关联信号 section" "grep -q '关联信号' $SCRIPT_DIR/common/skills/jdbean-rule-learning/SKILL.md"
check "rule-learning has 关联触发规则 type" "grep -q '关联触发规则' $SCRIPT_DIR/common/skills/jdbean-rule-learning/SKILL.md"
check "rule-learning has trigger example" "grep -q '触发概念.*必须关联' $SCRIPT_DIR/common/skills/jdbean-rule-learning/SKILL.md"

echo ""
echo "--- /learn command ---"
check "/learn has 关联触发规则 type" "grep -q '关联触发规则' $SCRIPT_DIR/commands/learn.md"
check "/learn routes to learned-rules.md" "grep -q '关联触发规则.*learned-rules' $SCRIPT_DIR/commands/learn.md"

echo ""
echo "--- completeness-checker agent ---"
check "checker has Section E" "grep -q 'Implicit association completeness' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"
check "checker has association warning output" "grep -q 'Implicit Association Warnings' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"
check "checker is non-blocking (WARNING)" "grep -q 'WARNING check' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"

echo ""
echo "--- jdbean-draft-pipeline skill ---"
check "pipeline references 隐式关联检查" "grep -q '隐式关联' $SCRIPT_DIR/domains/finance/skills/jdbean-draft-pipeline/SKILL.md"
check "pipeline self-check has association item" "grep -q '关联触发' $SCRIPT_DIR/domains/finance/skills/jdbean-draft-pipeline/SKILL.md"

echo ""
echo "--- PRD template ---"
check "template has 隐式关联提醒 section" "grep -q '隐式关联提醒' $SCRIPT_DIR/common/templates/draft-prd.md"

echo ""
echo "--- relation-types.yaml ---"
check "has implies relation" "grep -q 'implies' $SCRIPT_DIR/_meta/relation-types.yaml"

echo ""
echo "--- jdbean-ground-check skill ---"
check "ground-check has 关联触发规则检查" "grep -q '关联触发规则检查' $SCRIPT_DIR/common/skills/jdbean-ground-check/SKILL.md"
check "ground-check checks glossary coverage" "grep -q '术语表' $SCRIPT_DIR/common/skills/jdbean-ground-check/SKILL.md"
check "ground-check checks circular" "grep -q '循环关联' $SCRIPT_DIR/common/skills/jdbean-ground-check/SKILL.md"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

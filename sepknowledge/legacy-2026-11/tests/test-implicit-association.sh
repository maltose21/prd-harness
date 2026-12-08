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
LEARNED_RULES="$SCRIPT_DIR/domains/finance/knowledge/learned-rules.md"
check "learned-rules.md exists" "test -f $LEARNED_RULES"
check "has association format comment" "grep -q '关联触发规则格式' $LEARNED_RULES"
check "format has 触发概念 field" "grep -q '触发概念' $LEARNED_RULES"
check "format has 必须关联 field" "grep -q '必须关联' $LEARNED_RULES"
check "format has 类型 field" "grep -q '类型.*关联触发' $LEARNED_RULES"

echo ""
echo "--- rule-learning skill ---"
RULE_LEARNING="$SCRIPT_DIR/domains/finance/skills/sep-rule-learning/SKILL.md"
check "rule-learning has 关联信号 section" "grep -q '关联信号' $RULE_LEARNING"
check "rule-learning has 关联触发规则 type" "grep -q '关联触发规则' $RULE_LEARNING"
check "rule-learning has trigger example" "grep -q '触发概念.*必须关联' $RULE_LEARNING"

echo ""
echo "--- /learn command ---"
LEARN_CMD="$SCRIPT_DIR/domains/finance/commands/learn.md"
check "/learn has 关联触发规则 type" "grep -q '关联触发规则' $LEARN_CMD"
check "/learn routes to learned-rules.md" "grep -q '关联触发规则.*learned-rules' $LEARN_CMD"

echo ""
echo "--- completeness-checker skill ---"
COMPLETENESS_CHECKER="$SCRIPT_DIR/common/skills/sep-completeness-checker/SKILL.md"
COMPLETENESS_CHECKER_TEMPLATE="$SCRIPT_DIR/common/skills/sep-completeness-checker/template.md"
check "checker has Section E" "grep -q 'Implicit association completeness' $COMPLETENESS_CHECKER"
check "checker has association warning output" "grep -q 'Implicit Association Warnings' $COMPLETENESS_CHECKER_TEMPLATE"
check "checker is non-blocking (WARNING)" "grep -q 'WARNING 检查\|WARNING check' $COMPLETENESS_CHECKER"

echo ""
echo "--- prd-pipeline skill ---"
DRAFT_PIPELINE="$SCRIPT_DIR/common/skills/sep-draft-pipeline/SKILL.md"
check "pipeline references 隐式关联检查" "grep -q '隐式关联' $DRAFT_PIPELINE"
check "pipeline self-check has association item" "grep -q '关联触发类型' $DRAFT_PIPELINE"

echo ""
echo "--- PRD template ---"
PRD_TEMPLATE="$SCRIPT_DIR/common/templates/prd-draft-template.md"
check "template has 隐式关联提醒 section" "grep -q '隐式关联提醒' $PRD_TEMPLATE"

echo ""
echo "--- relation-types.yaml ---"
check "has implies relation" "grep -q 'implies' $SCRIPT_DIR/_meta/relation-types.yaml"

echo ""
echo "--- ground-check skill ---"
GROUND_CHECK="$SCRIPT_DIR/domains/finance/skills/sep-ground-check/SKILL.md"
check "ground-check has 关联触发规则检查" "grep -q '关联触发规则检查' $GROUND_CHECK"
check "ground-check checks glossary coverage" "grep -q '术语表' $GROUND_CHECK"
check "ground-check checks circular" "grep -q '循环关联' $GROUND_CHECK"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

#!/usr/bin/env bash
# Test: parallel verification agents definitions and pipeline wiring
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

echo "=== Test Suite: parallel verification agents ==="

echo ""
echo "--- Verifier skill files exist (migrated agents → common/skills) ---"
for agent in jdbean-terminology-verifier jdbean-completeness-checker jdbean-language-compliance jdbean-constitution-checker; do
  check "$agent SKILL.md exists" "test -f $SCRIPT_DIR/common/skills/$agent/SKILL.md"
  check "$agent has frontmatter" "head -1 $SCRIPT_DIR/common/skills/$agent/SKILL.md | grep -q '^---'"
  check "$agent is a parallel verification skill" "grep -qi 'parallel.*verification\|verification skill' $SCRIPT_DIR/common/skills/$agent/SKILL.md"
done

echo ""
echo "--- terminology-verifier specifics ---"
check "checks glossary.md" "grep -q 'glossary.md' $SCRIPT_DIR/common/skills/jdbean-terminology-verifier/SKILL.md"
check "checks synonym conflicts" "grep -q '同义词' $SCRIPT_DIR/common/skills/jdbean-terminology-verifier/SKILL.md"
check "checks system attribution" "grep -q '归属' $SCRIPT_DIR/common/skills/jdbean-terminology-verifier/SKILL.md"

echo ""
echo "--- completeness-checker specifics ---"
check "checks draft 9 sections" "grep -q '9 mandatory sections' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"
check "checks deliver 6 sections" "grep -q '6 delivery sections' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"
check "deliver forbids source markers" "grep -q '\\[ref:\\]' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"
check "checks acceptance criteria" "grep -q '验收标准' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"
check "checks question routing" "grep -qi 'routing\|路由' $SCRIPT_DIR/common/skills/jdbean-completeness-checker/SKILL.md"

echo ""
echo "--- language-compliance specifics ---"
check "catches soft technical terms" "grep -q '调用链路' $SCRIPT_DIR/common/skills/jdbean-language-compliance/SKILL.md"
check "catches async callback" "grep -q '异步回调' $SCRIPT_DIR/common/skills/jdbean-language-compliance/SKILL.md"
check "catches degrade fallback" "grep -q '降级兜底' $SCRIPT_DIR/common/skills/jdbean-language-compliance/SKILL.md"
check "allows constitution terms" "grep -q '幂等.*Keep\|幂等.*as-is' $SCRIPT_DIR/common/skills/jdbean-language-compliance/SKILL.md"
check "checks code artifacts" "grep -q 'SQL' $SCRIPT_DIR/common/skills/jdbean-language-compliance/SKILL.md"

echo ""
echo "--- Pipeline wiring (parallel verification now lives in deliver-pipeline) ---"
DELIVER="$SCRIPT_DIR/domains/finance/skills/jdbean-deliver-pipeline/SKILL.md"
check "deliver-pipeline mentions 4-dim verification" "grep -q '4维\|4 个验证' $DELIVER"
check "deliver-pipeline mentions parallel" "grep -q '并行' $DELIVER"
check "terminology-verifier registered in common pack" "grep -q 'terminology-verifier' $SCRIPT_DIR/common/pack.yaml"
check "constitution-checker registered in common pack" "grep -q 'constitution-checker' $SCRIPT_DIR/common/pack.yaml"
check "deliver-pipeline mentions completeness-checker" "grep -q 'completeness-checker' $DELIVER"
check "deliver-pipeline mentions language-compliance" "grep -q 'language-compliance' $DELIVER"
check "deliver-pipeline mentions terminology-verifier" "grep -q 'terminology-verifier' $DELIVER"
check "deliver-pipeline mentions constitution-checker" "grep -q 'constitution-checker' $DELIVER"
check "deliver-pipeline has goal definition" "grep -q 'Goal\|北极星' $DELIVER"

echo ""
echo "--- Draft pipeline specialist checks ---"
DRAFT="$SCRIPT_DIR/domains/finance/skills/jdbean-draft-pipeline/SKILL.md"
check "draft-pipeline mentions terminology-verifier" "grep -q 'terminology-verifier' $DRAFT"
check "draft-pipeline mentions constitution-checker" "grep -q 'constitution-checker' $DRAFT"
check "draft contract registers terminology-verifier" "grep -q 'jdbean-terminology-verifier' $SCRIPT_DIR/node-contracts/scenario/draft.yaml"
check "draft contract registers constitution-checker" "grep -q 'jdbean-constitution-checker' $SCRIPT_DIR/node-contracts/scenario/draft.yaml"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

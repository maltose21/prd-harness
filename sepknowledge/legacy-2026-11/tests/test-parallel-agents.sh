#!/usr/bin/env bash
# Test: parallel verification skills definitions and pipeline wiring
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

echo "=== Test Suite: parallel verification skills ==="

echo ""
echo "--- Skill files exist ---"
# terminology-verifier is a domain (积分商城) review skill; the other two are common QA skills. All 3 converted agent→skill (context:fork + agent:Explore).
TERMINOLOGY_VERIFIER="$SCRIPT_DIR/domains/finance/skills/sep-terminology-verifier/SKILL.md"
COMPLETENESS_CHECKER="$SCRIPT_DIR/common/skills/sep-completeness-checker/SKILL.md"
LANGUAGE_COMPLIANCE="$SCRIPT_DIR/common/skills/sep-language-compliance/SKILL.md"
for agentpath in "$TERMINOLOGY_VERIFIER" "$COMPLETENESS_CHECKER" "$LANGUAGE_COMPLIANCE"; do
  name="$(basename "$(dirname "$agentpath")")"
  check "$name SKILL.md exists" "test -f $agentpath"
  check "$name has frontmatter" "head -1 $agentpath | grep -q '^---'"
  check "$name tools limited to Read/Grep" "grep -q 'allowed-tools:.*Read.*Grep' $agentpath"
done

echo ""
echo "--- terminology-verifier specifics ---"
check "checks glossary.md" "grep -q 'glossary.md' $TERMINOLOGY_VERIFIER"
check "checks synonym conflicts" "grep -q '同义词' $TERMINOLOGY_VERIFIER"
check "checks system attribution" "grep -q '归属' $TERMINOLOGY_VERIFIER"

echo ""
echo "--- completeness-checker specifics ---"
check "checks 9 sections" "grep -q '背景与动机' $COMPLETENESS_CHECKER"
check "checks acceptance criteria" "grep -q '验收标准' $COMPLETENESS_CHECKER"
check "checks question routing" "grep -qi 'routing\|路由' $COMPLETENESS_CHECKER"

echo ""
echo "--- language-compliance specifics ---"
check "catches soft technical terms" "grep -q '调用链路' $LANGUAGE_COMPLIANCE"
check "catches async callback" "grep -q '异步回调' $LANGUAGE_COMPLIANCE"
check "catches degrade fallback" "grep -q '降级兜底' $LANGUAGE_COMPLIANCE"
check "allows constitution terms" "grep -q '幂等.*保留原样\|幂等.*Keep\|幂等.*as-is' $LANGUAGE_COMPLIANCE"
check "checks code artifacts" "grep -q 'SQL' $LANGUAGE_COMPLIANCE"

echo ""
echo "--- Pipeline wiring ---"
DRAFT_PIPELINE="$SCRIPT_DIR/common/skills/sep-draft-pipeline/SKILL.md"
check "prd-pipeline mentions 5 agents" "grep -q '5 个.*agent\|5个.*agent\|五维' $DRAFT_PIPELINE"
check "prd-pipeline mentions parallel" "grep -q '并行' $DRAFT_PIPELINE"
check "prd-pipeline mentions terminology-verifier" "grep -q 'terminology-verifier' $DRAFT_PIPELINE"
check "prd-pipeline mentions completeness-checker" "grep -q 'completeness-checker' $DRAFT_PIPELINE"
check "prd-pipeline mentions language-compliance" "grep -q 'language-compliance' $DRAFT_PIPELINE"
check "prd-pipeline has goal definition" "grep -q 'Goal' $DRAFT_PIPELINE"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

#!/usr/bin/env bash
# Test: ground-check graph consistency dimension
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL="$SCRIPT_DIR/common/skills/jdbean-ground-check/SKILL.md"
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

echo "=== Test Suite: ground-check graph consistency ==="

echo ""
echo "--- New dimension exists ---"
check "has graph consistency heading" "grep -q '图谱一致性' $SKILL"
check "has Dangling Nodes check" "grep -q 'Dangling' $SKILL"
check "has Orphan Rules check" "grep -q 'Orphan' $SKILL"
check "has Broken Code Links check" "grep -q 'Broken Code Links' $SKILL"
check "has Stale Mappings check" "grep -q 'Stale Mappings' $SKILL"
check "has Constitution Coverage check" "grep -q 'Constitution Coverage' $SKILL"

echo ""
echo "--- References correct files ---"
check "references graph.md" "grep -q '_meta/graph.md' $SKILL"
check "references business-rules.md" "grep -q 'business-rules.md' $SKILL"
check "references common-risks.md" "grep -q 'common-risks.md' $SKILL"
check "checks code-truth six-file set" "grep -q 'code-truth 六件套' $SKILL"
check "references application code-truth knowledge" "grep -q 'applications/<repo>/knowledge' $SKILL"
check "references constitution.md" "grep -q 'constitution.md' $SKILL"
check "references asset-index for staleness" "grep -q 'asset-index.yaml' $SKILL"

echo ""
echo "--- Output template updated ---"
check "report template has graph section" "grep -q '图谱一致性' $SKILL"
check "report mentions 8 dimensions" "grep -q '8 个维度' $SKILL"
check "has product cognition maturity section" "grep -q '产品认知成熟度' $SKILL"
check "mentions 24 applications" "grep -q '24 个应用\|24 应用' $SKILL"

echo ""
echo "--- Severity levels correct ---"
check "Dangling Nodes is Error" "grep -A2 'Dangling Nodes' $SKILL | grep -q 'Error\|❌'"
check "Orphan Rules is Warning" "grep -A2 'Orphan Rules' $SKILL | grep -q 'Warning\|⚠️'"
check "Broken Code Links is Error" "grep -A2 'Broken Code Links' $SKILL | grep -q 'Error\|❌'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

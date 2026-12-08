#!/usr/bin/env bash
# Test: archived source-annotator content verification additions
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="$SCRIPT_DIR/agents/_deprecated/source-annotator.md"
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

echo "=== Test Suite: source-annotator content verification ==="

echo ""
echo "--- Archived agent replacement ---"
check "archived source-annotator exists" "test -f $AGENT"
check "production source-annotator is not active" "test ! -f $SCRIPT_DIR/agents/source-annotator.md"
check "archive README says source is in writer" "grep -q 'source-annotator.*prd-writer' $SCRIPT_DIR/agents/_deprecated/README.md"

echo ""
echo "--- Content verification section exists ---"
check "has Content-Level Verification heading" "grep -q 'Content-Level Verification' $AGENT"
check "has Verification Matrix" "grep -q 'Verification Matrix' $AGENT"
check "has Match result definition" "grep -q '\*\*Match\*\*' $AGENT"
check "has Weak Match result definition" "grep -q '\*\*Weak Match\*\*' $AGENT"
check "has No Match result definition" "grep -q '\*\*No Match\*\*' $AGENT"
check "has Skip result definition" "grep -q '\*\*Skip\*\*' $AGENT"

echo ""
echo "--- Verification covers all source types ---"
check "verifies business-rules.md" "grep -q 'business-rules.md' $AGENT"
check "verifies glossary.md" "grep -q 'glossary.md' $AGENT"
check "verifies constitution.md" "grep -q 'constitution.md' $AGENT"
check "verifies learned-rules.md" "grep -q 'learned-rules.md' $AGENT"
check "marks PM确认 as Skip" "grep -q 'PM确认' $AGENT && grep -q 'Skip' $AGENT"

echo ""
echo "--- Output format ---"
check "has 溯源存疑 marker" "grep -q '溯源存疑' $AGENT"
check "has summary format" "grep -q 'verified.*weak\|matched.*verifiable' $AGENT"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

#!/usr/bin/env bash
# Test: source-annotator content verification additions
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="$SCRIPT_DIR/common/agents/source-annotator.md"
HOOKS="$SCRIPT_DIR/common/hooks/hooks.json"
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
check "verifies jd-sep code context" "grep -q 'code-context/jd-sep' $AGENT"
check "verifies fin-point-mall code context" "grep -q 'code-context/fin-point-mall' $AGENT"
check "marks PM确认 as Skip" "grep -q 'PM确认' $AGENT && grep -q 'Skip' $AGENT"

echo ""
echo "--- Output format ---"
check "has 溯源存疑 marker" "grep -q '溯源存疑' $AGENT"
check "has summary format" "grep -q 'verified.*weak\|matched.*verifiable' $AGENT"

echo ""
echo "--- Current-state assertion guard ---"
check "has current-state assertion guard" "grep -q 'Current-State Assertion Guard' $AGENT"
check "reads kb-status freshness" "grep -q '_meta/kb-status.md' $AGENT && grep -q 'Stale Source' $AGENT"
check "marks stale sources suspicious" "grep -q '溯源存疑:来源过期' $AGENT && grep -q 'origin/release' $AGENT"
check "checks same action" "grep -q 'Same action' $AGENT && grep -q '创建时校验.*执行时兜底' $AGENT"
check "checks same timing" "grep -q 'Same timing' $AGENT && grep -q '成功后回写.*失败时写备注' $AGENT"
check "checks same object" "grep -q 'Same object' $AGENT && grep -q '分片/青绿/父子/伊藤' $AGENT"
check "checks branch direction" "grep -q 'Same branch direction' $AGENT && grep -q '白名单放行.*黑名单拦截' $AGENT"
check "has 现状声明存疑 marker" "grep -q '现状声明存疑' $AGENT"

echo ""
echo "--- Hook wiring ---"
check "hook checks strong current-state claims" "grep -q '强现状声明' $HOOKS"
check "hook checks stale source freshness" "grep -q '_meta/kb-status.md' $HOOKS && grep -q '溯源存疑:来源过期' $HOOKS"
check "hook checks same action" "grep -q '同一业务动作' $HOOKS && grep -q '创建时校验.*执行时兜底' $HOOKS"
check "hook checks same timing" "grep -q '同一发生时机' $HOOKS && grep -q '成功后回写.*失败时写备注' $HOOKS"
check "hook checks same object" "grep -q '同一对象范围' $HOOKS && grep -q '分片/青绿/父子/伊藤' $HOOKS"
check "hook checks branch direction" "grep -q '同一分支方向' $HOOKS && grep -q '白名单放行.*黑名单拦截' $HOOKS"
check "hook emits 现状声明存疑 marker" "grep -q '现状声明存疑' $HOOKS"
check "hooks JSON is valid" "python3 -m json.tool $HOOKS"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

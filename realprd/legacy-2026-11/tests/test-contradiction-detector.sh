#!/usr/bin/env bash
# Test: archived contradiction-detector definition and current hook replacement
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="$SCRIPT_DIR/agents/_deprecated/contradiction-detector.md"
HOOKS="$SCRIPT_DIR/hooks/hooks.json"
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

echo "=== Test Suite: contradiction-detector ==="

echo ""
echo "--- Archived agent file ---"
check "archived agent file exists" "test -f $AGENT"
check "production agent is not active" "test ! -f $SCRIPT_DIR/agents/contradiction-detector.md"
check "archive README documents replacement" "grep -q 'contradiction-detector' $SCRIPT_DIR/agents/_deprecated/README.md && grep -q 'card-prd-reviewer' $SCRIPT_DIR/agents/_deprecated/README.md && grep -q 'card-extract-pipeline' $SCRIPT_DIR/agents/_deprecated/README.md"
check "has YAML frontmatter" "head -1 $AGENT | grep -q '^---'"
check "name is contradiction-detector" "grep -q 'name: contradiction-detector' $AGENT"
check "tools limited to Read and Grep" "grep -q 'tools:.*Read.*Grep' $AGENT"
check "has Direct contradiction type" "grep -q 'Direct' $AGENT"
check "has Implicit contradiction type" "grep -q 'Implicit' $AGENT"
check "has Override contradiction type" "grep -q 'Override' $AGENT"
check "has Temporal contradiction type" "grep -q 'Temporal' $AGENT"
check "references business-rules.md" "grep -q 'business-rules.md' $AGENT"
check "references constitution.md" "grep -q 'constitution.md' $AGENT"
check "references conflicts.md" "grep -q 'conflicts.md' $AGENT"

echo ""
echo "--- Hook wiring ---"
check "hooks.json is valid JSON" "python3 -c 'import json; json.load(open(\"$HOOKS\"))'"
check "hooks.json has contradiction prompt" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Write\"]
prompts = [hook[\"prompt\"] for entry in write_hooks for hook in entry[\"hooks\"] if \"prompt\" in hook]
assert any(\"矛盾\" in p for p in prompts), \"No contradiction prompt found\"
'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

#!/usr/bin/env bash
# Test: contradiction-detector agent definition and hook wiring
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="$SCRIPT_DIR/common/skills/jdbean-contradiction-detector/SKILL.md"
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
echo "--- Agent file ---"
check "agent file exists" "test -f $AGENT"
check "has YAML frontmatter" "head -1 $AGENT | grep -q '^---'"
check "name is contradiction-detector" "grep -q 'name: jdbean-contradiction-detector' $AGENT"
check "skill is read-only (no modify)" "grep -qi 'Read-only\|never modify' $AGENT"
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

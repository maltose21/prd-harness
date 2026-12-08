#!/usr/bin/env bash
# Integration test: verify hooks.json structure
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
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

echo "=== Test Suite: hooks.json integration ==="
echo ""

echo "--- Structure ---"
check "hooks.json is valid JSON" "python3 -c 'import json; json.load(open(\"$HOOKS\"))'"
check "has SessionStart" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"SessionStart\" in d[\"hooks\"]'"
check "has PreToolUse" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"PreToolUse\" in d[\"hooks\"]'"
check "has PostToolUse" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"PostToolUse\" in d[\"hooks\"]'"
check "has Stop" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"Stop\" in d[\"hooks\"]'"

echo ""
echo "--- PreToolUse/Write is command type ---"
check "Write hook is command type" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Write\"]
assert len(write_hooks) == 1
assert write_hooks[0][\"hooks\"][0][\"type\"] == \"command\"
'"
check "Edit hook has validator command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
edit_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Edit\"]
assert len(edit_hooks) == 1
assert any(hook.get(\"type\") == \"command\" and hook.get(\"command\") == \"hooks/validate-prd-write.sh\" for hook in edit_hooks[0][\"hooks\"])
'"
check "MultiEdit hook has validator command" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
multi_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"MultiEdit\"]
assert len(multi_hooks) == 1
assert any(hook.get(\"type\") == \"command\" and hook.get(\"command\") == \"hooks/validate-prd-write.sh\" for hook in multi_hooks[0][\"hooks\"])
'"

echo ""
echo "--- PostToolUse PRD feedback exists ---"
check "PostToolUse covers Write/Edit/MultiEdit" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
post_by_matcher = {h[\"matcher\"]: h for h in d[\"hooks\"][\"PostToolUse\"]}
assert {\"Write\", \"Edit\", \"MultiEdit\"}.issubset(post_by_matcher)
for matcher in (\"Write\", \"Edit\", \"MultiEdit\"):
    assert post_by_matcher[matcher][\"hooks\"][0][\"type\"] == \"prompt\"
    assert post_by_matcher[matcher][\"hooks\"][1][\"type\"] == \"prompt\"
'"

echo ""
echo "--- Stop is agent type ---"
check "Stop hook is agent type" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
stop_hook = d[\"hooks\"][\"Stop\"][0][\"hooks\"][0]
assert stop_hook[\"type\"] == \"agent\"
assert \"tools\" in stop_hook
'"
check "Stop prompt separates draft and deliver" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt = d[\"hooks\"][\"Stop\"][0][\"hooks\"][0][\"prompt\"]
assert \"Draft/Deliver 分流检查\" in prompt
assert \"不得要求 §8 溯源记录\" in prompt
assert \"[ref:]\" in prompt and \"[高置信]\" in prompt
'"

echo ""
echo "--- SessionStart mentions freshness ---"
check "SessionStart prompt includes freshness check" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt = d[\"hooks\"][\"SessionStart\"][0][\"hooks\"][0][\"prompt\"]
assert \"新鲜度\" in prompt or \"TTL\" in prompt or \"freshness\" in prompt
'"

echo ""
echo "--- validate-prd-write.sh exists and is executable ---"
check "validator script exists" "test -f $SCRIPT_DIR/hooks/validate-prd-write.sh"
check "validator script is executable" "test -x $SCRIPT_DIR/hooks/validate-prd-write.sh"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

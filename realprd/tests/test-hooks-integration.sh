#!/usr/bin/env bash
# Integration tests for the current prd_flow-based hook contract.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOKS="$SCRIPT_DIR/hooks/hooks.json"
PASS=0
FAIL=0

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd"; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: hooks.json integration ==="

check "valid JSON and current event set" "python3 - <<'PY'
import json
from pathlib import Path
d = json.loads(Path('$HOOKS').read_text())
assert set(d['hooks']) == {'PreToolUse', 'PostToolUse', 'SessionStart'}
PY"

check "all command hooks use one root fallback order" "python3 - <<'PY'
import json
from pathlib import Path
d = json.loads(Path('$HOOKS').read_text())
expected = 'PLUGIN_ROOT=\"\${CLAUDE_PLUGIN_ROOT:-\${CODEX_PLUGIN_ROOT:-\$PWD}}\"'
commands = [h.get('command', '') for groups in d['hooks'].values() for group in groups for h in group.get('hooks', []) if h.get('type') == 'command']
assert commands
assert all(c.startswith(expected) for c in commands), commands
PY"

check "all command hook targets exist and are executable" "python3 - <<'PY'
from pathlib import Path
import json
import re
root = Path('$SCRIPT_DIR')
data = json.loads(Path('$HOOKS').read_text())
bad = []
for event, groups in data['hooks'].items():
    for group in groups:
        for hook in group.get('hooks', []):
            if hook.get('type') != 'command':
                continue
            names = re.findall(r'PLUGIN_ROOT/hooks/([A-Za-z0-9_.-]+)', hook.get('command', ''))
            if not names:
                bad.append(f\"{event}: no hook target\")
            for name in names:
                path = root / 'hooks' / name
                if not path.is_file() or not path.stat().st_mode & 0o111:
                    bad.append(f'{event}: missing/non-executable {name}')
assert not bad, bad
PY"

check "pre and post prd_flow cover every write tool including apply_patch" "python3 - <<'PY'
import json
from pathlib import Path
d = json.loads(Path('$HOOKS').read_text())
matcher = 'Write|Edit|MultiEdit|apply_patch'
for event, phase in [('PreToolUse', 'pre'), ('PostToolUse', 'post')]:
    groups = [g for g in d['hooks'][event] if g['matcher'] == matcher and any(f'hook {phase}' in h.get('command', '') for h in g['hooks'])]
    assert len(groups) == 1, (event, groups)
PY"

check "knowledge postwrite checks share one apply_patch-capable matcher" "python3 - <<'PY'
import json
from pathlib import Path
d = json.loads(Path('$HOOKS').read_text())
matcher = 'Write|Edit|MultiEdit|apply_patch'
groups = [g for g in d['hooks']['PostToolUse'] if g['matcher'] == matcher and any('validate-module-dimensions' in h.get('command', '') for h in g['hooks'])]
assert len(groups) == 1
commands = [h.get('command', '') for h in groups[0]['hooks']]
assert any('validate-module-dimensions' in c for c in commands)
assert any('check-knowledge-postwrite' in c for c in commands)
assert not any(g['matcher'] in {'Write', 'Edit', 'MultiEdit'} for g in d['hooks']['PostToolUse'])
PY"

check "SessionStart retains deterministic knowledge health check" "python3 - <<'PY'
import json
from pathlib import Path
d = json.loads(Path('$HOOKS').read_text())
hook = d['hooks']['SessionStart'][0]['hooks'][0]
assert hook['type'] == 'command'
assert 'check-knowledge-session' in hook['command']
PY"

for script in prd_flow.py check-knowledge-session.sh validate-module-dimensions.sh check-knowledge-postwrite.sh; do
  check "$script exists and is executable" "test -f '$SCRIPT_DIR/hooks/$script' && test -x '$SCRIPT_DIR/hooks/$script'"
done

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

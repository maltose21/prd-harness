#!/usr/bin/env bash
# Current hooks contract: prd_flow owns native write admission and receipts.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 - "$ROOT" <<'PY'
import json
import re
import sys
from pathlib import Path
root = Path(sys.argv[1])
data = json.loads((root / 'common/hooks/hooks.json').read_text())
assert set(data['hooks']) == {'PreToolUse', 'PostToolUse'}
matcher = 'Write|Edit|MultiEdit|apply_patch'
expected_root = 'PLUGIN_ROOT="${CLAUDE_PLUGIN_ROOT:-${CODEX_PLUGIN_ROOT:-$PWD}}"'
for event, phase in [('PreToolUse', 'pre'), ('PostToolUse', 'post')]:
    groups = data['hooks'][event]
    assert len(groups) == 1 and groups[0]['matcher'] == matcher
    hook = groups[0]['hooks'][0]
    assert hook['type'] == 'command'
    assert hook['command'].startswith(expected_root)
    assert f'hook {phase}' in hook['command']
    names = re.findall(r'PLUGIN_ROOT/([A-Za-z0-9_./-]+)', hook['command'])
    assert names
    for name in names:
        path = root / name
        assert path.is_file() and path.stat().st_mode & 0o111, path
print('PASS: current prd_flow hooks, apply_patch matcher and plugin-root fallback')
PY

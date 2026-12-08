#!/usr/bin/env bash
# Integration test: verify hooks.json structure
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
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

echo ""
echo "--- PostToolUse source annotation covers writes and edits ---"
check "PostToolUse source annotation hook covers Edit/MultiEdit/Write" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
items = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Edit|MultiEdit|Write\"]
prompt_hooks = [hook for item in items for hook in item[\"hooks\"] if hook.get(\"type\") == \"prompt\"]
assert len(prompt_hooks) >= 1
assert any(\"溯源标注覆盖率检查\" in hook.get(\"prompt\", \"\") for hook in prompt_hooks)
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
check "validator script exists" "test -f $SCRIPT_DIR/common/hooks/validate-prd-write.sh"
check "validator script is executable" "test -x $SCRIPT_DIR/common/hooks/validate-prd-write.sh"

echo ""
echo "--- Codex/Claude plugin-root fallback ---"
check "validator hook supports Codex and Claude roots" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
commands = []
for item in d[\"hooks\"].get(\"PreToolUse\", []) + d[\"hooks\"].get(\"PostToolUse\", []):
    for hook in item.get(\"hooks\", []):
        if hook.get(\"type\") == \"command\":
            commands.append(hook.get(\"command\", \"\"))
validator_commands = [cmd for cmd in commands if \"validate-prd-write.sh\" in cmd]
assert len(validator_commands) == 2
for cmd in validator_commands:
    assert \"CODEX_PLUGIN_ROOT\" in cmd
    assert \"CLAUDE_PLUGIN_ROOT\" in cmd
    assert \"PWD\" in cmd
'"

check "validator hook commands execute via CODEX_PLUGIN_ROOT" "python3 - <<'PY'
from pathlib import Path
import json
import os
import base64
import subprocess
import tempfile

root = Path('$SCRIPT_DIR')
hooks = json.loads((root / 'common/hooks/hooks.json').read_text(encoding='utf-8'))
pre_commands = []
post_commands = []
for item in hooks['hooks'].get('PreToolUse', []):
    for hook in item.get('hooks', []):
        if hook.get('type') == 'command' and 'validate-prd-write.sh' in hook.get('command', ''):
            pre_commands.append(hook['command'])
for item in hooks['hooks'].get('PostToolUse', []):
    for hook in item.get('hooks', []):
        if hook.get('type') == 'command' and 'validate-prd-write.sh' in hook.get('command', ''):
            post_commands.append(hook['command'])
assert len(pre_commands) == 1
assert len(post_commands) == 1
pre_command = pre_commands[0]
post_command = post_commands[0]

base_env = os.environ.copy()
base_env['CODEX_PLUGIN_ROOT'] = str(root)
base_env.pop('CLAUDE_PLUGIN_ROOT', None)

clean_env = base_env.copy()
clean_env['CODEX_FILE_PATH'] = 'docs/prd/test-001/draft/v1.md'
clean = subprocess.run(
    pre_command,
    input=(root / 'tests/fixtures/prd-clean.md').read_bytes(),
    shell=True,
    env=clean_env,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
)
assert clean.returncode == 0, clean.stderr.decode('utf-8', errors='ignore')

dirty_env = base_env.copy()
dirty_env['CODEX_FILE_PATH'] = 'docs/prd/test-002/draft/v1.md'
dirty = subprocess.run(
    pre_command,
    input=(root / 'tests/fixtures/prd-dirty.md').read_bytes(),
    shell=True,
    env=dirty_env,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
)
assert dirty.returncode == 2, dirty.stderr.decode('utf-8', errors='ignore')

post_env = base_env.copy()
post_env['CODEX_FILE_PATH'] = 'docs/prd/test-missing/draft/v1.md'
post = subprocess.run(
    post_command,
    input=b'',
    shell=True,
    env=post_env,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
)
assert post.returncode == 0, post.stderr.decode('utf-8', errors='ignore')

with tempfile.TemporaryDirectory() as workdir:
    valid_png = Path(workdir) / 'docs/prototypes/test-real/frame-01.png'
    valid_png.parent.mkdir(parents=True)
    valid_png.write_bytes(base64.b64decode(
        'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/p9sAAAAASUVORK5CYII='
    ))
    valid_png.with_suffix('.html').write_text('<html><body>prototype evidence</body></html>\n', encoding='utf-8')
    deliver_content = (root / 'tests/fixtures/deliver-real-proto.md').read_text(encoding='utf-8')
    deliver_env = base_env.copy()
    deliver_env.pop('CODEX_PROJECT_DIR', None)
    deliver_env.pop('CLAUDE_PROJECT_DIR', None)
    deliver_env['CODEX_FILE_PATH'] = 'docs/prd/test-real/deliver/final.md'
    deliver = subprocess.run(
        pre_command,
        input=deliver_content.encode('utf-8'),
        shell=True,
        cwd=workdir,
        env=deliver_env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    assert deliver.returncode == 0, deliver.stderr.decode('utf-8', errors='ignore')

with tempfile.TemporaryDirectory() as project_dir, tempfile.TemporaryDirectory() as workdir:
    project = Path(project_dir)
    target = project / 'docs/prd/test-post/draft/v1.md'
    target.parent.mkdir(parents=True)
    target.write_bytes((root / 'tests/fixtures/prd-dirty.md').read_bytes())

    post_dirty_env = base_env.copy()
    post_dirty_env['CODEX_PROJECT_DIR'] = str(project)
    post_dirty_env['CODEX_FILE_PATH'] = 'docs/prd/test-post/draft/v1.md'
    post_dirty = subprocess.run(
        post_command,
        input=b'',
        shell=True,
        cwd=workdir,
        env=post_dirty_env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    stderr = post_dirty.stderr.decode('utf-8', errors='ignore')
    assert post_dirty.returncode == 0, stderr
    assert 'POST-EDIT' in stderr and '技术细节' in stderr, stderr
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

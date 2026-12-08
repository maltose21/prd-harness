#!/usr/bin/env bash
# Current six-skill package, manifests and active-document boundaries.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 - "$ROOT" <<'PY'
import json
import re
import sys
from pathlib import Path
root = Path(sys.argv[1])
expected = {
    'card-extract-pipeline', 'card-knowledge-loader', 'card-prd-writer',
    'card-prd-reviewer', 'card-deliver-pipeline', 'card-knowledge-harvest',
}
actual = {p.parent.name for p in (root/'skills').glob('*/SKILL.md')}
assert actual == expected, (sorted(expected-actual), sorted(actual-expected))
for rel in ['.claude-plugin/plugin.json', '.codex-plugin/plugin.json', 'hooks/hooks.json']:
    json.loads((root/rel).read_text())
claude = json.loads((root/'.claude-plugin/plugin.json').read_text())
codex = json.loads((root/'.codex-plugin/plugin.json').read_text())
for key in ['name', 'description', 'version', 'author', 'skills', 'hooks', 'keywords']:
    assert claude[key] == codex[key], key
assert (root/'AGENTS.md').read_bytes() == (root/'CLAUDE.md').read_bytes(), 'AGENTS/CLAUDE drift'
reviewer = (root/'skills/card-prd-reviewer/SKILL.md').read_text()
assert 'context: fork' in reviewer and 'agent: Explore' in reviewer
assert 'allowed-tools: [Read, Grep, Glob]' in reviewer
writer = (root/'skills/card-prd-writer/SKILL.md').read_text()
assert '最多两次审核' in writer and 'prd_flow.py ground' in writer
for rel in ['knowledge/templates/prd-by-type.md', 'knowledge/process/prd-writing-contract.md', 'docs/prd-flow.md', 'commands/prd.md']:
    assert (root/rel).is_file(), rel
for base in [root/'README.md', root/'CLAUDE.md', *list((root/'commands').glob('*.md')), *list((root/'skills').glob('*/SKILL.md'))]:
    text = base.read_text()
    assert not re.search(r'(?<![\w-])engine/(?:run|nodes|graph|state)\.py', text), f'{base}: archived engine reference'
run_all = (root/'tests/run-all.sh').read_text()
all_tests = {p.name for p in (root/'tests').glob('test-*.sh')}
referenced = set(re.findall(r'SCRIPT_DIR/(test-[^"\s]+\.sh)', run_all))
assert all_tests == referenced, (sorted(all_tests-referenced), sorted(referenced-all_tests))
assert 'SCRIPT_DIR/run-prd.sh' in run_all
assert '../engine/test_state.py' not in run_all
print(f'PASS: six skills, manifests, current writer/reviewer and {len(all_tests)} discovered test suites')
PY

#!/usr/bin/env bash
# Current six-skill package and test-discovery contract.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 - "$ROOT" <<'PY'
import json
import re
import sys
from pathlib import Path
root = Path(sys.argv[1])
expected = {
    'common/skills/sep-extract-pipeline/SKILL.md',
    'common/skills/sep-knowledge-loader/SKILL.md',
    'common/skills/sep-prd-writer/SKILL.md',
    'domains/finance/skills/sep-prd-reviewer/SKILL.md',
    'common/skills/sep-deliver-pipeline/SKILL.md',
    'domains/finance/skills/sep-knowledge-harvest/SKILL.md',
}
actual = {str(p.relative_to(root)) for base in (root/'common/skills', root/'domains/finance/skills') for p in base.glob('*/SKILL.md')}
assert actual == expected, (sorted(expected-actual), sorted(actual-expected))
assert (root/'AGENTS.md').read_bytes() == (root/'CLAUDE.md').read_bytes(), 'AGENTS/CLAUDE drift'
for rel in ['.claude-plugin/plugin.json', '.codex-plugin/plugin.json', 'common/hooks/hooks.json']:
    json.loads((root/rel).read_text())
for rel in ['CHANGELOG.md', 'KB_V2.md', 'OWNERS.md', 'index.json', 'slot-map.json', 'scenes.json', 'type-registry.json', '_index/cards.json']:
    path = root/'domains/finance/knowledge'/rel
    assert path.is_file(), path
    if path.suffix == '.json':
        json.loads(path.read_text())
run_all = (root/'tests/run-all.sh').read_text()
all_tests = {p.name for p in (root/'tests').glob('test-*.sh')}
referenced = set(re.findall(r'SCRIPT_DIR/(test-[^"\s]+\.sh)', run_all))
assert all_tests == referenced, (sorted(all_tests-referenced), sorted(referenced-all_tests))
assert 'SCRIPT_DIR/run-prd.sh' in run_all
for base in [root/'CLAUDE.md', root/'README.md', *list((root/'common/commands').glob('*.md')), *list((root/'domains/finance/commands').glob('*.md'))]:
    text = base.read_text()
    assert 'node-contracts/' not in text, f'{base}: archived node-contracts reference'
print(f'PASS: six skills, dual KB indexes, package metadata and {len(all_tests)} discovered test suites')
PY

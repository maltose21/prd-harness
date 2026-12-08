#!/usr/bin/env bash
# Test: plugin packaging assets stay discoverable and internally consistent.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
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

echo "=== Test Suite: plugin assets ==="

echo ""
echo "--- Manifest ---"
check "plugin manifests are valid JSON" "python3 -m json.tool '$SCRIPT_DIR/.claude-plugin/plugin.json' && python3 -m json.tool '$SCRIPT_DIR/.codex-plugin/plugin.json'"
check "plugin manifests stay in sync" "python3 - <<'PY'
import json
from pathlib import Path
root = Path('$SCRIPT_DIR')
claude = json.loads((root / '.claude-plugin/plugin.json').read_text())
codex = json.loads((root / '.codex-plugin/plugin.json').read_text())
assert claude == codex, 'Claude and Codex plugin manifests differ'
PY"
check "plugin manifest has required identity" "python3 - <<'PY'
import json
from pathlib import Path
root = Path('$SCRIPT_DIR')
data = json.loads((root / '.codex-plugin/plugin.json').read_text())
required = ['name', 'description', 'version', 'author']
missing = [key for key in required if not data.get(key)]
assert not missing, missing
assert data['name'] == 'realprd'
assert isinstance(data['author'], dict) and data['author'].get('name')
PY"
check "plugin manifest uses team author identity" "python3 - <<'PY'
import json
from pathlib import Path

root = Path('$SCRIPT_DIR')
data = json.loads((root / '.codex-plugin/plugin.json').read_text())
assert data['author']['name'] == 'RealPRD Team'
assert 'cuizhaoming' not in json.dumps(data, ensure_ascii=False)
PY"
check "plugin manifest describes dual-layer knowledge" "python3 - <<'PY'
import json
from pathlib import Path
root = Path('$SCRIPT_DIR')
data = json.loads((root / '.codex-plugin/plugin.json').read_text())
description = data.get('description', '')
assert 'Core/Product' in description and '双层知识库' in description
PY"
check "plugin manifest exposes project skills" "python3 - <<'PY'
import json
from pathlib import Path

root = Path('$SCRIPT_DIR')
data = json.loads((root / '.codex-plugin/plugin.json').read_text())
skills = data.get('skills')
assert skills == './skills/', skills
skill_dir = root / skills
assert skill_dir.is_dir(), skills
assert any(skill_dir.glob('*/SKILL.md')), 'no project SKILL.md files exposed'
PY"
check "plugin manifest has discovery interface metadata" "python3 - <<'PY'
import json
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
data = json.loads((root / '.codex-plugin/plugin.json').read_text())
interface = data.get('interface') or {}
assert interface.get('displayName') == 'RealPRD'
assert interface.get('shortDescription')
assert interface.get('longDescription')
assert interface.get('developerName') == 'RealPRD Team'
assert 'Interactive' in interface.get('capabilities', [])
assert any('/extract' in prompt for prompt in interface.get('defaultPrompt', []))
assert any('/design' in prompt for prompt in interface.get('defaultPrompt', []))
keywords = data.get('keywords') or []
assert 'prd' in keywords and 'knowledge-base' in keywords
command_names = {path.stem for path in (root / 'commands').glob('*.md')}
for prompt in interface.get('defaultPrompt', []):
    for command in re.findall(r'/([a-z][a-z-]+)', prompt):
        assert command in command_names, f'defaultPrompt references missing /{command}'
PY"
check "public docs mention both plugin manifests" "grep -q '.codex-plugin/plugin.json' '$SCRIPT_DIR/README.md' && grep -q '.claude-plugin/plugin.json' '$SCRIPT_DIR/README.md' && grep -q '.codex-plugin/plugin.json' '$SCRIPT_DIR/AGENTS.md' && grep -q '.claude-plugin/plugin.json' '$SCRIPT_DIR/CLAUDE.md'"
check "README exposes both rule entrypoints" "grep -q 'AGENTS.md' '$SCRIPT_DIR/README.md' && grep -q 'CLAUDE.md' '$SCRIPT_DIR/README.md' && grep -q 'Codex 入口' '$SCRIPT_DIR/README.md' && grep -q 'Claude Code 入口' '$SCRIPT_DIR/README.md' && ! grep -q '规则来源.*写在 \[CLAUDE.md\].*看那份文件' '$SCRIPT_DIR/README.md'"
check "active docs avoid single Claude-only rule entrypoint" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
scan_roots = [
    root / 'README.md',
    root / 'commands',
    root / 'skills',
    root / 'knowledge/process',
    root / 'docs/sharing-brd-to-prd.md',
    root / 'docs/workflow.mmd',
    root / 'docs/sharing-flow.mmd',
    root / 'deliverables',
    root / '.claude/workflows/README.md',
]
bad = []
for item in scan_roots:
    files = [item] if item.is_file() else [p for p in item.rglob('*') if p.is_file()]
    for path in files:
        if any(part in path.parts for part in ('_deprecated', 'superpowers')):
            continue
        text = path.read_text(errors='ignore')
        for line_no, line in enumerate(text.splitlines(), 1):
            if 'CLAUDE.md' in line and 'AGENTS.md' not in line:
                bad.append(f'{path.relative_to(root)}:{line_no}: {line[:160]}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "README references existing project-rule sections" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
readme = (root / 'README.md').read_text(errors='ignore')
agents = (root / 'AGENTS.md').read_text(errors='ignore')
claude = (root / 'CLAUDE.md').read_text(errors='ignore')
target_line = next(line for line in readme.splitlines() if 'AGENTS.md' in line and 'CLAUDE.md' in line and '详细说明' in line)
names = re.findall(r'「([^」]+)」', target_line)
assert names, target_line
for name in names:
    assert name in agents and name in claude, name
assert 'Plugin 组件' not in target_line
PY"
check "top-level research summary declares historical boundary" "grep -q '历史边界' '$SCRIPT_DIR/BRD-to-PRD生态调研-执行摘要.md' && grep -q '不是当前执行指令源' '$SCRIPT_DIR/BRD-to-PRD生态调研-执行摘要.md' && grep -q 'AGENTS.md.*CLAUDE.md' '$SCRIPT_DIR/BRD-to-PRD生态调研-执行摘要.md'"
check "AGENTS and CLAUDE project rules stay in sync" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
agents = (root / 'AGENTS.md').read_text(errors='ignore')
claude = (root / 'CLAUDE.md').read_text(errors='ignore')
marker = '## 工作元原则'
assert marker in agents and marker in claude
agents_rules = agents.split(marker, 1)[1].strip()
claude_rules = claude.split(marker, 1)[1].strip()
if agents_rules != claude_rules:
    raise SystemExit('AGENTS.md and CLAUDE.md project rule bodies differ')
PY"
check "project hard-rule skill names exist" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
skill_names = set()
for skill_file in (root / 'skills').glob('*/SKILL.md'):
    text = skill_file.read_text(errors='ignore')
    match = re.search(r'^name:\s*(\S+)', text, re.M)
    if match:
        skill_names.add(match.group(1))

missing = []
for doc_name in ('AGENTS.md', 'CLAUDE.md'):
    text = (root / doc_name).read_text(errors='ignore')
    match = re.search(r'## ⚠️ 硬规则.*?(?=\n---\n)', text, flags=re.S)
    if not match:
        missing.append(f'{doc_name}: missing hard-rule block')
        continue
    hard_rule = match.group(0)
    tick = chr(96)
    code_span_re = re.escape(tick) + '([^' + re.escape(tick) + ']+)' + re.escape(tick)
    for code_span in re.findall(code_span_re, hard_rule):
        for token in code_span.split('/'):
            name = token.removeprefix('realprd:')
            if name.startswith('card-') and name not in skill_names:
                missing.append(f'{doc_name}: {name}')

if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "project hard-rule task table stays in sync" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')

def hard_rule_rows(doc_name: str) -> list[tuple[str, tuple[str, ...]]]:
    text = (root / doc_name).read_text(errors='ignore')
    match = re.search(r'## ⚠️ 硬规则.*?(?=\n---\n)', text, flags=re.S)
    if not match:
        raise SystemExit(f'{doc_name}: missing hard-rule block')
    rows = []
    for line in match.group(0).splitlines():
        stripped = line.strip()
        if not stripped.startswith('|'):
            continue
        if '---' in stripped or '任务' in stripped:
            continue
        cells = [cell.strip() for cell in stripped.strip('|').split('|')]
        if len(cells) < 2:
            continue
        task = re.sub(r'\s+', ' ', cells[0])
        tick = chr(96)
        skill_pattern = re.escape(tick) + r'(card-[^' + re.escape(tick) + r']+)' + re.escape(tick)
        skills = tuple(sorted(re.findall(skill_pattern, cells[1])))
        rows.append((task, skills))
    return rows

agents_rows = hard_rule_rows('AGENTS.md')
claude_rows = hard_rule_rows('CLAUDE.md')
if agents_rows != claude_rows:
    print('AGENTS.md hard-rule rows:')
    print('\n'.join(map(str, agents_rows)))
    print('CLAUDE.md hard-rule rows:')
    print('\n'.join(map(str, claude_rows)))
    raise SystemExit(1)
PY"
check "project hard-rule preserves skill-observer boundary" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
required_fragments = [
    'PRD/知识任务',
    '禁止手写绕过',
    '参照知识库自己手写',
    'skill-observer',
    'Grafana',
    '冷启动',
    '帮我写个PRD',
    'card-extract-pipeline',
    'card-draft-pipeline',
    'card-deliver-pipeline',
    'card-knowledge-loader',
    'card-prd-reviewer',
    'card-knowledge-distill',
    'card-knowledge-harvest',
    'card-rule-learning',
    'card-chat-intake',
    'card-ground-check',
    '/sync-core',
    'card-distill-extractor',
]

missing = []
for doc_name in ('AGENTS.md', 'CLAUDE.md'):
    text = (root / doc_name).read_text(errors='ignore')
    match = re.search(r'## ⚠️ 硬规则.*?(?=\n---\n)', text, flags=re.S)
    if not match:
        missing.append(f'{doc_name}: missing hard-rule block')
        continue
    hard_rule = match.group(0)
    for fragment in required_fragments:
        if fragment not in hard_rule:
            missing.append(f'{doc_name}: missing {fragment}')

if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "project hard-rule avoids local hook implementation claims" "! grep -q 'PostToolUse matcher' '$SCRIPT_DIR/AGENTS.md' '$SCRIPT_DIR/CLAUDE.md'"
check "project rules use rule-level source wording" "grep -q '每条业务规则与关键输出业务信息标注来源' '$SCRIPT_DIR/AGENTS.md' && grep -q '每条业务规则与关键输出业务信息标注来源' '$SCRIPT_DIR/CLAUDE.md' && ! grep -q '每个字段标注来源' '$SCRIPT_DIR/AGENTS.md' '$SCRIPT_DIR/CLAUDE.md'"
check "project rules scope PRD knowledge to launched finals" "grep -q '已上线终版 PRD 沉淀' '$SCRIPT_DIR/AGENTS.md' && grep -q '已上线终版 PRD 沉淀' '$SCRIPT_DIR/CLAUDE.md' && grep -q '已上线终版 PRD 沉淀' '$SCRIPT_DIR/README.md' && grep -q '已上线终版 PRD 沉淀' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && ! grep -q 'PM 确认/口述/PRD 沉淀' '$SCRIPT_DIR/AGENTS.md' '$SCRIPT_DIR/CLAUDE.md' '$SCRIPT_DIR/README.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "run-all includes every test suite" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
all_tests = {path.name for path in (root / 'tests').glob('test-*.sh')}
run_all = (root / 'tests/run-all.sh').read_text(errors='ignore')
referenced = set(re.findall(r'test-[A-Za-z0-9_-]+\.sh', run_all))
missing = sorted(all_tests - referenced)
extra = sorted(referenced - all_tests)
if missing or extra:
    if missing:
        print('Missing from run-all.sh:')
        print('\n'.join(missing))
    if extra:
        print('Referenced but absent:')
        print('\n'.join(extra))
    raise SystemExit(1)
PY"

echo ""
echo "--- Commands ---"
check "command set matches published architecture" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
expected = {
    'ask', 'deliver', 'design', 'distill', 'draft', 'extract',
    'ground-check', 'harvest', 'intake', 'learn', 'sync-core',
}
actual = {path.stem for path in (root / 'commands').glob('*.md')}
missing = sorted(expected - actual)
extra = sorted(actual - expected)
if missing or extra:
    if missing:
        print('Missing commands:')
        print('\n'.join(missing))
    if extra:
        print('Unexpected commands:')
        print('\n'.join(extra))
    raise SystemExit(1)
PY"
check "public command tables cover command set" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
commands = {path.stem for path in (root / 'commands').glob('*.md')}
tick = chr(96)

def command_refs(path: Path) -> set[str]:
    text = path.read_text(errors='ignore')
    return {match.removeprefix('/') for match in re.findall(re.escape(tick) + r'(/[a-z][a-z-]+)' + re.escape(tick), text)}

readme_refs = command_refs(root / 'README.md')
agents_refs = command_refs(root / 'AGENTS.md')
claude_refs = command_refs(root / 'CLAUDE.md')

for label, refs in [('README.md', readme_refs), ('AGENTS.md', agents_refs), ('CLAUDE.md', claude_refs)]:
    missing = sorted(commands - refs)
    extra = sorted(refs - commands)
    if missing or extra:
        if missing:
            print(f'{label}: missing public command refs: ' + ', '.join('/' + name for name in missing))
        if extra:
            print(f'{label}: unknown public command refs: ' + ', '.join('/' + name for name in extra))
        raise SystemExit(1)
PY"
check "all command files have valid frontmatter" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'commands').glob('*.md')):
    text = path.read_text(errors='ignore')
    if not text.startswith('---') or '---' not in text[3:]:
        bad.append(f'{path.relative_to(root)}: missing frontmatter fence')
        continue
    header = text.split('---', 2)[1]
    for key in ('description', 'argument-hint', 'allowed-tools'):
        if not re.search(rf'^{key}:\s*.+', header, flags=re.M):
            bad.append(f'{path.relative_to(root)}: missing {key}')
    if not re.search(r'^allowed-tools:\s*\[[^\]]+\]', header, flags=re.M):
        bad.append(f'{path.relative_to(root)}: allowed-tools must be inline list')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "slash command references resolve" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
command_names = {path.stem for path in (root / 'commands').glob('*.md')}
scan_files = [root / 'README.md', root / 'AGENTS.md', root / 'CLAUDE.md']
# Generated Core-sync reports contain code paths, not command instructions.
scan_files += sorted(path for path in (root / 'docs').glob('*.md') if not path.match('sync-core-report-*.md'))
scan_files += sorted((root / 'commands').glob('*.md'))
scan_files += sorted((root / 'skills').glob('*/SKILL.md'))
bad = []
tick = chr(96)
pattern = re.compile(re.escape(tick) + r'/([a-z][a-z-]+)' + re.escape(tick))
# Unknown commands in active guides remain failures; only generated reports are excluded.
unknown_command = 'missing-test-command'
assert unknown_command not in command_names
assert pattern.findall(tick + '/' + unknown_command + tick) == [unknown_command]
assert pattern.findall(tick + '/extract' + tick) == ['extract']
for path in scan_files:
    text = path.read_text(errors='ignore')
    for name in pattern.findall(text):
        if name not in command_names:
            bad.append(f'{path.relative_to(root)} -> /{name}')
if bad:
    print('\n'.join(sorted(set(bad))))
    raise SystemExit(1)
PY"
check "plain-text slash command references resolve" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
command_names = {path.stem for path in (root / 'commands').glob('*.md')}
scan_files = [root / 'README.md', root / 'AGENTS.md', root / 'CLAUDE.md']
# Generated Core-sync reports contain code paths, not command instructions.
scan_files += sorted(path for path in (root / 'docs').glob('*.md') if not path.match('sync-core-report-*.md'))
scan_files += sorted((root / 'docs').glob('*.mmd'))
scan_files += sorted((root / 'commands').glob('*.md'))
scan_files += sorted((root / 'skills').glob('*/SKILL.md'))

# Match user-facing slash commands in prose/Mermaid while avoiding filesystem
# paths like knowledge/core/ and URLs like claude.ai/code.
tick = re.escape(chr(96))
pattern = re.compile(r'(?<![A-Za-z0-9_\u3400-\u9fff.' + tick + r'-])/(?P<name>[a-z][a-z-]+)(?![A-Za-z0-9_./-])')
unknown_command = 'missing-test-command'
assert unknown_command not in command_names
assert [match.group('name') for match in pattern.finditer('\u8bf7\u8fd0\u884c /' + unknown_command)] == [unknown_command]
assert [match.group('name') for match in pattern.finditer('\u8bf7\u8fd0\u884c /extract')] == ['extract']
assert not pattern.search('knowledge/core/')
bad = []
for path in scan_files:
    text = path.read_text(errors='ignore')
    for match in pattern.finditer(text):
        name = match.group('name')
        if name not in command_names:
            line_no = text.count('\n', 0, match.start()) + 1
            bad.append(f'{path.relative_to(root)}:{line_no} -> /{name}')
if bad:
    print('\n'.join(sorted(set(bad))))
    raise SystemExit(1)
PY"

echo ""
echo "--- Skills ---"
check "skill set matches published architecture" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
expected = {
    'card-brd-logic-critic',
    'card-chat-intake',
    'card-chat-parser',
    'card-completeness-checker',
    'card-deliver-pipeline',
    'card-distill-extractor',
    'card-draft-pipeline',
    'card-extract-pipeline',
    'card-ground-check',
    'card-knowledge-distill',
    'card-knowledge-harvest',
    'card-knowledge-loader',
    'card-language-compliance',
    'card-prd-reviewer',
    'card-prd-thinking-extractor',
    'card-prd-writer',
    'card-question-router',
    'card-reality-gap-checker',
    'card-rule-graduation',
    'card-rule-learning',
    'card-scope-filter',
    'card-solution-design',
    'card-solution-reviewer',
}
actual = {path.parent.name for path in (root / 'skills').glob('*/SKILL.md')}
missing = sorted(expected - actual)
extra = sorted(actual - expected)
if missing or extra:
    if missing:
        print('Missing skills:')
        print('\n'.join(missing))
    if extra:
        print('Unexpected skills:')
        print('\n'.join(extra))
    raise SystemExit(1)
PY"
check "all skill frontmatter names match directory" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'skills').glob('*/SKILL.md')):
    text = path.read_text(errors='ignore')
    if not text.startswith('---') or '---' not in text[3:]:
        bad.append(f'{path.relative_to(root)}: missing frontmatter')
        continue
    header = text.split('---', 2)[1]
    match = re.search(r'^name:\s*(\S+)', header, flags=re.M)
    if not match:
        bad.append(f'{path.relative_to(root)}: missing name')
    elif match.group(1) != path.parent.name:
        bad.append(f'{path.relative_to(root)}: name={match.group(1)} dir={path.parent.name}')
    if not re.search(r'^description:\s*(?:\S|\|)', header, flags=re.M):
        bad.append(f'{path.relative_to(root)}: missing description')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "README command/skill counts match filesystem" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
readme = (root / 'README.md').read_text(errors='ignore')
actual_commands = len(list((root / 'commands').glob('*.md')))
actual_skills = len(list((root / 'skills').glob('*/SKILL.md')))
command_match = re.search(r'commands/\s+(\d+) 个', readme)
skill_match = re.search(r'skills/\s+(\d+) 个 skill', readme)
assert command_match, 'README missing commands count'
assert skill_match, 'README missing skills count'
assert int(command_match.group(1)) == actual_commands, (command_match.group(1), actual_commands)
assert int(skill_match.group(1)) == actual_skills, (skill_match.group(1), actual_skills)
PY"

echo ""
echo "--- Hooks ---"
check "hooks.json is valid JSON" "python3 -m json.tool '$SCRIPT_DIR/hooks/hooks.json'"
check "all hook command paths exist and are executable" "python3 - <<'PY'
from pathlib import Path
import json
import os
import re
root = Path('$SCRIPT_DIR')
data = json.loads((root / 'hooks/hooks.json').read_text())
bad = []
for event, groups in data.get('hooks', {}).items():
    if not isinstance(groups, list):
        bad.append(f'{event}: groups must be list')
        continue
    for group_index, group in enumerate(groups):
        for hook_index, hook in enumerate(group.get('hooks', [])):
            if hook.get('type') != 'command':
                continue
            command = hook.get('command')
            if not command:
                bad.append(f'{event}[{group_index}].hooks[{hook_index}]: missing command')
                continue
            if 'PLUGIN_ROOT' not in command:
                bad.append(f'{event}[{group_index}].hooks[{hook_index}]: 未用 PLUGIN_ROOT 回退定位 {command[:60]}')
                continue
            names = re.findall(r'PLUGIN_ROOT/hooks/([A-Za-z0-9_.-]+)', command)
            if not names:
                bad.append(f'{event}[{group_index}].hooks[{hook_index}]: 提取不到脚本名 {command[:60]}')
                continue
            for name in names:
                path = root / 'hooks' / name
                if not path.is_file():
                    bad.append(f'{event}[{group_index}].hooks[{hook_index}]: missing {name}')
                elif not os.access(path, os.X_OK):
                    bad.append(f'{event}[{group_index}].hooks[{hook_index}]: not executable {name}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "prewrite hook covers Write Edit MultiEdit" "python3 - <<'PY'
from pathlib import Path
import json
root = Path('$SCRIPT_DIR')
data = json.loads((root / 'hooks/hooks.json').read_text())
pre = data['hooks'].get('PreToolUse', [])
seen = {group.get('matcher'): group for group in pre}
for matcher in ('Write', 'Edit', 'MultiEdit'):
    assert matcher in seen, matcher
    commands = [hook.get('command') for hook in seen[matcher].get('hooks', []) if hook.get('type') == 'command']
    assert any('hooks/validate-prd-write.sh' in c for c in commands), (matcher, commands)
PY"
check "docs mention L0 draft/design alignment safety net" "grep -q 'draft 与 design feature list 对齐异常' '$SCRIPT_DIR/README.md' && grep -q 'draft 与 design feature list 对齐异常' '$SCRIPT_DIR/hooks/validate-prd-l0.sh' && grep -q 'draft/design对齐' '$SCRIPT_DIR/hooks/hooks.json'"

echo ""
echo "--- Deliverables ---"
check "deliverables declare historical non-runtime boundary" "grep -q '不是 RealPRD plugin 的运行入口' '$SCRIPT_DIR/deliverables/README.md' && grep -q '当前运行入口' '$SCRIPT_DIR/deliverables/README.md'"
check "all-in-one package stays non-runtime" "test -f '$SCRIPT_DIR/deliverables/card-prd-allinone-package/README.md' && grep -q '历史便携式单包实验交付物' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/README.md' && grep -q '不是当前 RealPRD plugin 的运行入口' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/README.md' && grep -q 'skills/card-prd-allinone' '$SCRIPT_DIR/.gitignore' && test ! -d '$SCRIPT_DIR/skills/card-prd-allinone'"
check "all-in-one package mirrors current four-stage flow" "test -f '$SCRIPT_DIR/deliverables/card-prd-allinone-package/card-prd-allinone/references/solution-design.md' && test -f '$SCRIPT_DIR/deliverables/card-prd-allinone-package/card-prd-allinone/references/solution-reviewer.md' && grep -q '/design（产品方案 feature list）' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/card-prd-allinone/SKILL.md' && grep -q 'Phase 1.5' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/card-prd-allinone/SKILL.md' && grep -q 'design 阶段 feature list 已审核收敛' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/card-prd-allinone/references/draft-pipeline.md' && grep -q 'draft 不再含 §0.6' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/card-prd-allinone/references/completeness-checker.md'"
check "deliverable sub-readmes declare historical boundary" "grep -q '历史交付物边界' '$SCRIPT_DIR/deliverables/sub-prd-writer-framework/README.md' && grep -q '不是 RealPRD plugin 的运行入口' '$SCRIPT_DIR/deliverables/sub-prd-writer-framework/README.md' && grep -q '历史交付物边界' '$SCRIPT_DIR/deliverables/sub-prd-reviewer-framework/README.md' && grep -q '不是 RealPRD plugin 的运行入口' '$SCRIPT_DIR/deliverables/sub-prd-reviewer-framework/README.md'"
check "deliverables use current generator and reviewer paths" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'deliverables').rglob('*.md')):
    if '_deprecated' in path.parts:
        continue
    text = path.read_text(errors='ignore')
    tick = chr(96)
    stale = [
        '整个 ' + tick + 'generator/' + tick,
        '把 ' + tick + 'generator/' + tick,
        'sub-prd-writer-framework/generator',
        'deliverables/sub-prd-writer-framework/generator',
        'sub-prd-reviewer-framework/reviewer',
        'deliverables/sub-prd-reviewer-framework/reviewer',
    ]
    for needle in stale:
        if needle in text:
            bad.append(f'{path.relative_to(root)} -> {needle}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "deliverable active templates avoid RealPRD-old field wording" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
targets = [
    root / 'deliverables/sub-prd-writer-framework/card-generator/templates',
    root / 'deliverables/sub-prd-writer-framework/card-generator/references',
]
bad = []
pattern = re.compile(r'字段来源|展示字段|输出字段|返回字段|每个字段|每字段标来源|幂等键|技术去重')
for base in targets:
    for path in sorted(base.rglob('*.md')):
        text = path.read_text(errors='ignore')
        for line_no, line in enumerate(text.splitlines(), 1):
            if pattern.search(line):
                bad.append(f'{path.relative_to(root)}:{line_no}: {line[:140]}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "deliverables generator references existing local files" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
checks = {
    'deliverables/sub-prd-writer-framework/card-generator/SKILL.md': [
        'references/domain-shaping-guide.md',
        'templates/sub-prd-skill-template.md',
        'templates/prd-template.md',
        'references/output-checklist.md',
    ],
    'deliverables/sub-prd-writer-framework/card-generator/references/domain-shaping-guide.md': [
        '../templates/sub-prd-skill-template.md',
    ],
}
bad = []
for rel, refs in checks.items():
    path = root / rel
    text = path.read_text(errors='ignore')
    for ref in refs:
        if ref not in text:
            bad.append(f'{rel}: missing mention {ref}')
        if not (path.parent / ref).resolve().exists():
            bad.append(f'{rel}: missing target {ref}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "deliverables avoid user-facing raw hook event names" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'deliverables').rglob('*.md')):
    if '_deprecated' in path.parts:
        continue
    text = path.read_text(errors='ignore')
    for token in ('PreWrite hook', 'PostWrite hook', 'PreToolUse', 'PostToolUse'):
        if token in text:
            bad.append(f'{path.relative_to(root)} -> {token}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "active docs avoid user-facing raw hook event names" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
scan_roots = [
    root / 'README.md',
    root / 'docs/sharing-brd-to-prd.md',
    root / 'docs/workflow.mmd',
    root / 'docs/sharing-flow.mmd',
    root / 'commands',
    root / 'skills',
    root / 'knowledge/process',
]
tokens = ('PreToolUse', 'PostToolUse', 'UserPromptSubmit', 'SubagentStop', 'Stop L0', 'Stop:', '| Stop |', 'Stop 语义层', 'Stop 门禁', '阻止 stop')
bad = []
for item in scan_roots:
    files = [item] if item.is_file() else [p for p in item.rglob('*.md')]
    for path in files:
        if any(part in path.parts for part in ('_deprecated',)):
            continue
        text = path.read_text(errors='ignore')
        for token in tokens:
            if token in text:
                bad.append(f'{path.relative_to(root)} -> {token}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

echo ""
echo "--- Workspace hygiene ---"
check "workspace contains no macOS metadata files" "! find '$SCRIPT_DIR' -name '.DS_Store' -type f | grep -q ."
check "workspace contains no local cache/log/temp artifacts" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
ignored_dirs = {'.git'}
for path in root.rglob('*'):
    if any(part in ignored_dirs for part in path.parts):
        continue
    if path.is_dir() and path.name in {'__pycache__', '.pytest_cache', '.ruff_cache', '.mypy_cache'}:
        bad.append(str(path.relative_to(root)) + '/')
    elif path.is_file() and path.suffix in {'.pyc', '.log', '.tmp', '.bak'}:
        bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(sorted(bad)))
    raise SystemExit(1)
PY"
check "workspace avoids unprofessional session aliases" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in root.rglob('*'):
    if '.git' in path.parts or not path.is_file():
        continue
    try:
        text = path.read_text(errors='ignore')
    except OSError:
        continue
    bad_terms = [
        '/' + 'fuck' + '-goal',
        'fuck' + '-goal',
        '黑' + '哥',
        '本项目' + '用户',
    ]
    if any(term in text for term in bad_terms):
        bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(sorted(bad)))
    raise SystemExit(1)
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

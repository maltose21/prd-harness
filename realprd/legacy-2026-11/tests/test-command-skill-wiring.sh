#!/usr/bin/env bash
# Test: command files and loader point to active card-* skills and Phase 1 grounding inputs.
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

echo "=== Test Suite: command skill wiring ==="

echo ""
echo "--- Active skill path references ---"
check "all active skills/* references resolve" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
scan_roots = [
    root / 'commands',
    root / 'hooks' / 'hooks.json',
    root / 'skills',
    root / 'knowledge',
    root / 'rules',
    root / 'README.md',
    root / 'CLAUDE.md',
    root / 'AGENTS.md',
]

files = []
for item in scan_roots:
    if not item.exists():
        continue
    if item.is_file():
        files.append(item)
    else:
        files.extend(p for p in item.rglob('*') if p.is_file() and '_deprecated' not in p.parts)

# Trace IDs use domains/<domain>/skills/<stage>/<app>/<skill>, not repo paths.
trace_id_re = re.compile(r'\bdomains/[A-Za-z0-9_-]+/skills/[A-Za-z0-9_-]+/[A-Za-z0-9_-]+/[A-Za-z0-9_-]+\b')
repo_skill_re = re.compile(r'skills/([A-Za-z0-9_-]+)/')

def repo_skill_dirs(text):
    return repo_skill_re.findall(trace_id_re.sub('', text))

assert repo_skill_dirs('skills/card-prd-writer/') == ['card-prd-writer']
assert repo_skill_dirs('./skills/card-missing/SKILL.md') == ['card-missing']
assert repo_skill_dirs('domains/finance/skills/02-sub-prd/card/card-deliver-pipeline') == []
assert repo_skill_dirs('domains/finance/skills/02-sub-prd/card/card-deliver-pipeline skills/card-missing/') == ['card-missing']
assert repo_skill_dirs('domains/finance/skills/card-missing/') == ['card-missing']

missing = []
for path in files:
    text = path.read_text(errors='ignore')
    for skill_dir in repo_skill_dirs(text):
        if not (root / 'skills' / skill_dir / 'SKILL.md').is_file():
            missing.append(f'{path.relative_to(root)} -> skills/{skill_dir}/')

if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "realprd:* skill references resolve" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
skill_names = set()
for skill_file in (root / 'skills').glob('*/SKILL.md'):
    text = skill_file.read_text(errors='ignore')
    match = re.search(r'^name:\\s*(\\S+)', text, re.M)
    if match:
        skill_names.add(match.group(1))

scan_files = []
for item in [root / 'commands', root / 'skills', root / 'hooks' / 'hooks.json']:
    if item.is_file():
        scan_files.append(item)
    else:
        scan_files.extend(p for p in item.rglob('*') if p.is_file())

missing = []
for path in scan_files:
    text = path.read_text(errors='ignore')
    for match in re.finditer(r'realprd:([A-Za-z0-9_-]+)', text):
        if match.group(1) not in skill_names:
            missing.append(f'{path.relative_to(root)} -> realprd:{match.group(1)}')

if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "active docs do not invoke legacy skill names" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
legacy = [
    'knowledge-loader', 'extract-pipeline', 'draft-pipeline', 'deliver-pipeline',
    'knowledge-distill', 'knowledge-harvest', 'chat-intake', 'chat-parser',
    'distill-extractor', 'ground-check', 'prd-writer', 'prd-reviewer',
    'scope-filter', 'language-compliance', 'completeness-checker',
    'rule-learning', 'rule-graduation', 'reality-gap-checker',
    'brd-logic-critic', 'question-router',
]
scan_roots = [root / 'commands', root / 'hooks' / 'hooks.json', root / 'skills', root / 'knowledge', root / 'rules', root / 'README.md', root / 'CLAUDE.md', root / 'AGENTS.md']
scan_roots.extend(sorted((root / 'docs').glob('*.md')))
scan_roots.extend(sorted((root / 'docs').glob('*.mmd')))
files = []
for item in scan_roots:
    if not item.exists():
        continue
    if item.is_file():
        files.append(item)
    else:
        files.extend(p for p in item.rglob('*') if p.is_file() and '_deprecated' not in p.parts)

hits = []
tick = chr(96)
for path in files:
    text = path.read_text(errors='ignore')
    for name in legacy:
        patterns = [
            rf'skills/{re.escape(name)}/',
            rf'realprd:{re.escape(name)}\b',
            rf'(?<!card-)(?<!card:){tick}?{re.escape(name)}{tick}?\s+skill',
            rf'(?<!card-)\*\*{re.escape(name)}\*\*',
        ]
        if any(re.search(pattern, text) for pattern in patterns):
            hits.append(f'{path.relative_to(root)} -> {name}')

if hits:
    print('\n'.join(sorted(set(hits))))
    raise SystemExit(1)
PY"
check "active docs avoid deprecated pipeline names" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
scan_roots = [root / 'commands', root / 'skills', root / 'knowledge/process', root / 'knowledge/templates', root / 'README.md', root / 'docs/sharing-brd-to-prd.md', root / 'docs/workflow.mmd', root / 'docs/sharing-flow.mmd']
bad = []
for item in scan_roots:
    files = [item] if item.is_file() else [p for p in item.rglob('*') if p.is_file()]
    for path in files:
        text = path.read_text(errors='ignore')
        if 'prd-structurizer' in text:
            bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(sorted(set(bad))))
    raise SystemExit(1)
PY"
check "active docs avoid bare legacy skill names" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
legacy = [
    'extract-pipeline', 'draft-pipeline', 'deliver-pipeline',
    'knowledge-loader', 'knowledge-distill', 'knowledge-harvest',
    'chat-parser', 'rule-graduation', 'brd-logic-critic',
    'reality-gap-checker', 'question-router', 'prd-writer', 'prd-reviewer',
]
scan_roots = [
    root / 'commands',
    root / 'skills',
    root / 'knowledge' / 'process',
    root / 'knowledge' / 'templates',
    root / 'knowledge' / '_meta',
    root / 'README.md',
    root / 'CLAUDE.md',
    root / 'AGENTS.md',
]
files = []
for item in scan_roots:
    if item.is_file():
        files.append(item)
    elif item.exists():
        files.extend(p for p in item.rglob('*') if p.is_file() and '_deprecated' not in p.parts)

hits = []
for path in files:
    text = path.read_text(errors='ignore')
    for name in legacy:
        if re.search(rf'(?<!card-)\b{re.escape(name)}\b', text):
            hits.append(f'{path.relative_to(root)} -> {name}')
if hits:
    print('\n'.join(sorted(set(hits))))
    raise SystemExit(1)
PY"
check "commands reference card-knowledge-loader" "grep -q 'skills/card-knowledge-loader/' '$SCRIPT_DIR/commands/extract.md' && grep -q 'skills/card-knowledge-loader/' '$SCRIPT_DIR/commands/draft.md' && grep -q 'skills/card-knowledge-loader/' '$SCRIPT_DIR/commands/ask.md'"
check "skill-calling commands allow Skill tool" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
missing = []
for path in sorted((root / 'commands').glob('*.md')):
    text = path.read_text(errors='ignore')
    header = text.split('---', 2)[1] if text.startswith('---') else ''
    calls_skill = bool(re.search(r'\bskill\b|\bSkill\b|realprd:', text))
    tools_match = re.search(r'allowed-tools:\s*\[(.*?)\]', header, re.S)
    has_skill = bool(tools_match and re.search(r'"Skill"', tools_match.group(1)))
    if calls_skill and not has_skill:
        missing.append(str(path.relative_to(root)))

if missing:
    print('Commands mention skill but do not allow Skill tool:')
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "PRD and knowledge commands invoke owning skill in first step" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
expected = {
    'ask.md': 'card-knowledge-loader',
    'deliver.md': 'card-deliver-pipeline',
    'design.md': 'card-solution-design',
    'distill.md': 'card-knowledge-distill',
    'draft.md': 'card-draft-pipeline',
    'extract.md': 'card-extract-pipeline',
    'ground-check.md': 'card-ground-check',
    'harvest.md': 'card-knowledge-harvest',
    'intake.md': 'card-chat-intake',
    'learn.md': 'card-rule-learning',
    'sync-core.md': 'card-distill-extractor',
}
bad = []
for filename, skill in expected.items():
    path = root / 'commands' / filename
    text = path.read_text(errors='ignore')
    body = text.split('\n# ', 1)[-1]
    step_match = re.search(r'^#{2,3}\s+Step\s+[0-9]+[^\n]*\n(?P<block>.*?)(?=^#{2,3}\s+Step\s+[0-9]+|\Z)', body, flags=re.M | re.S)
    first_block = step_match.group(0) if step_match else body[:900]
    if skill not in first_block:
        bad.append(f'{filename}: first step does not invoke {skill}')
    if '禁止先自行' not in first_block:
        bad.append(f'{filename}: first step lacks bypass prohibition')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "draft command references card writer/reviewer" "grep -q 'skills/card-prd-writer/' '$SCRIPT_DIR/commands/draft.md' && grep -q 'skills/card-prd-reviewer/' '$SCRIPT_DIR/commands/draft.md'"
check "draft command requires §3-§5 source coverage" "grep -q '§3-§5' '$SCRIPT_DIR/commands/draft.md' && grep -q '验收标准和非功能条目' '$SCRIPT_DIR/commands/draft.md'"
check "draft pipeline requires §3-§5 source coverage" "grep -q '§3-§5 中每条业务规则、关键输出业务信息、验收标准和非功能条目都有溯源标注或确认标记' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md'"
check "draft command treats round limit as diagnostic gate" "grep -q '三轮未收敛时进入诊断闸' '$SCRIPT_DIR/commands/draft.md' && grep -q '三轮不是交付捷径' '$SCRIPT_DIR/commands/draft.md' && ! grep -q '剩余问题升级为 PM 追问' '$SCRIPT_DIR/commands/draft.md'"
check "PRD phase commands keep knowledge write boundary" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR') / 'commands'
extract = (root / 'extract.md').read_text(errors='ignore')
draft = (root / 'draft.md').read_text(errors='ignore')
deliver = (root / 'deliver.md').read_text(errors='ignore')
tick = chr(96)
assert f'此阶段不得写入 {tick}knowledge/{tick}' in extract
assert '此阶段不写入知识库' in draft
assert 'PRD 阶段不写知识库' in deliver
assert '直接写入并标来源' not in extract
PY"
check "deliver command references card validators" "grep -q 'card-language-compliance' '$SCRIPT_DIR/commands/deliver.md' && grep -q 'card-completeness-checker' '$SCRIPT_DIR/commands/deliver.md'"
check "hook scope-filter prompt references card skill" "grep -q 'skills/card-scope-filter/' '$SCRIPT_DIR/hooks/hooks.json'"
check "commands no longer allow Agent tool" "! grep -R '^allowed-tools:.*\"Agent\"' '$SCRIPT_DIR/commands'"
check "active skills no longer allow Agent tool" "! grep -R '^allowed-tools:.*\"Agent\"' '$SCRIPT_DIR/skills' --include='SKILL.md'"
check "active skills do not use legacy agent frontmatter" "! grep -R '^agent:' '$SCRIPT_DIR/skills' --include='SKILL.md'"
check "active skills avoid legacy main-agent wording" "! grep -R '主 agent\|子 agent' '$SCRIPT_DIR/skills' --include='SKILL.md'"
check "active skills do not allow Bash" "! grep -R '^allowed-tools:.*\"Bash\"' '$SCRIPT_DIR/skills' --include='SKILL.md'"
check "active skills do not instruct subagent usage" "! grep -R '使用 Agent\|subagent\|Agent [0-9]\|每个 agent' '$SCRIPT_DIR/skills' --include='SKILL.md'"
check "active skills declare explicit allowed tools" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR') / 'skills'
missing = []
for path in sorted(root.glob('card-*/SKILL.md')):
    text = path.read_text(errors='ignore')
    header = text.split('---', 2)[1] if text.startswith('---') else ''
    if not re.search(r'^allowed-tools:\s*\[[^\]]+\]', header, flags=re.M):
        missing.append(str(path.relative_to(root.parent)))
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "skill-calling skills allow Skill tool" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR') / 'skills'
missing = []
call_patterns = [
    re.compile(r'(调用|执行|启动|运行)[^\n]{0,40}\bskill\b', re.I),
    re.compile(r'card-[a-z-]+\s+skill', re.I),
    re.compile(r'realprd:card-[a-z-]+', re.I),
]
for path in sorted(root.glob('card-*/SKILL.md')):
    text = path.read_text(errors='ignore')
    header = text.split('---', 2)[1] if text.startswith('---') else ''
    body = text.split('---', 2)[2] if text.startswith('---') and '---' in text[3:] else text
    calls_skill = False
    for pattern in call_patterns:
        for match in pattern.finditer(body):
            snippet = match.group(0)
            if '本 skill' in snippet or '本skill' in snippet:
                continue
            calls_skill = True
            break
        if calls_skill:
            break
    tools_match = re.search(r'allowed-tools:\s*\[(.*?)\]', header, re.S)
    has_skill = bool(tools_match and re.search(r'"Skill"', tools_match.group(1)))
    if calls_skill and not has_skill:
        missing.append(str(path.relative_to(root.parent)))

if missing:
    print('Skills instruct skill calls but do not allow Skill tool:')
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "commands only use approved tools" "python3 - <<'PY'
from pathlib import Path
import ast
import re

approved = {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'AskUserQuestion', 'TodoWrite', 'Skill'}
bad = []
for path in sorted((Path('$SCRIPT_DIR') / 'commands').glob('*.md')):
    text = path.read_text(errors='ignore')
    header = text.split('---', 2)[1]
    match = re.search(r'allowed-tools:\s*(\[[^\n]+\])', header)
    if not match:
        bad.append(f'{path.name}: missing allowed-tools')
        continue
    tools = set(ast.literal_eval(match.group(1)))
    unknown = sorted(tools - approved)
    if unknown:
        bad.append(f'{path.name}: unknown tools {unknown}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "ground-check command stays read-only" "python3 - <<'PY'
from pathlib import Path
import ast
import re
text = (Path('$SCRIPT_DIR') / 'commands/ground-check.md').read_text(errors='ignore')
header = text.split('---', 2)[1]
tools = set(ast.literal_eval(re.search(r'allowed-tools:\s*(\[[^\n]+\])', header).group(1)))
if tools & {'Write', 'Edit', 'TodoWrite'}:
    print(sorted(tools & {'Write', 'Edit', 'TodoWrite'}))
    raise SystemExit(1)
PY"
check "state-changing commands allow Write" "python3 - <<'PY'
from pathlib import Path
import ast
import re
root = Path('$SCRIPT_DIR') / 'commands'
read_only = {'ground-check.md'}
bad = []
for path in sorted(root.glob('*.md')):
    if path.name in read_only:
        continue
    text = path.read_text(errors='ignore')
    header = text.split('---', 2)[1]
    tools = set(ast.literal_eval(re.search(r'allowed-tools:\s*(\[[^\n]+\])', header).group(1)))
    if 'Write' not in tools:
        bad.append(path.name)
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "Bash only allowed for shell-backed commands" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR') / 'commands'
allowed = {'ground-check.md', 'sync-core.md'}
bad = []
for path in root.glob('*.md'):
    header = path.read_text(errors='ignore').split('---', 2)[1]
    has_bash = bool(re.search(r'"Bash"', header))
    if has_bash and path.name not in allowed:
        bad.append(path.name)
    if path.name in allowed and not has_bash:
        bad.append(f'{path.name} missing Bash')
if bad:
    print('\n'.join(sorted(bad)))
    raise SystemExit(1)
PY"
check "knowledge write commands declare postwrite health check" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
targets = [
    root / 'commands/learn.md',
    root / 'commands/intake.md',
    root / 'commands/harvest.md',
    root / 'commands/distill.md',
    root / 'skills/card-rule-learning/SKILL.md',
    root / 'skills/card-chat-intake/SKILL.md',
    root / 'skills/card-knowledge-harvest/SKILL.md',
    root / 'skills/card-knowledge-distill/SKILL.md',
]
missing = []
for path in targets:
    text = path.read_text(errors='ignore')
    required = ['写后健康检查', 'hooks/check-knowledge-postwrite.sh', 'advisory', '不得直接声称“完全成功”']
    for needle in required:
        if needle not in text:
            missing.append(f'{path.relative_to(root)} missing {needle}')
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
echo ""
echo "--- Architecture docs stay skill-first ---"
check "README command count matches filesystem" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
readme = (root / 'README.md').read_text(errors='ignore')
actual = len(list((root / 'commands').glob('*.md')))
match = re.search(r'^commands/\s+(\d+) 个斜杠命令', readme, flags=re.M)
if not match or int(match.group(1)) != actual:
    print(f'README command count={match.group(1) if match else None}, actual={actual}')
    raise SystemExit(1)
PY"
check "README skill count matches filesystem" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
readme = (root / 'README.md').read_text(errors='ignore')
actual = len(list((root / 'skills').glob('*/SKILL.md')))
match = re.search(r'^skills/\s+(\d+) 个 skill', readme, flags=re.M)
if not match or int(match.group(1)) != actual:
    print(f'README skill count={match.group(1) if match else None}, actual={actual}')
    raise SystemExit(1)
PY"
check "README documents agents as deprecated" "grep -q 'agents/.*_deprecated/ 历史归档' '$SCRIPT_DIR/README.md'"
check "archived agent README maps to existing card skills" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
readme = (root / 'agents/_deprecated/README.md').read_text(errors='ignore')
bad = []
tick = chr(96)
pattern = r'skill ' + re.escape(tick) + r'([^' + re.escape(tick) + r']+)' + re.escape(tick) + '（' + re.escape(tick) + r'([^' + re.escape(tick) + r']+)' + re.escape(tick) + '）'
for skill_name, path in re.findall(pattern, readme):
    if not skill_name.startswith('card-'):
        bad.append(f'stale skill name: {skill_name}')
    if not path.startswith('skills/card-'):
        bad.append(f'stale skill path: {path}')
    if not (root / path / 'SKILL.md').is_file():
        bad.append(f'missing skill target: {path}/SKILL.md')
if 'skills/{name}/SKILL.md' in readme:
    bad.append('stale generic skills/{name}/SKILL.md wording')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "README documents reality grounding" "grep -q '现状接地' '$SCRIPT_DIR/README.md'"
check "README documents judgment cards" "grep -q 'knowledge/judgment-cards/' '$SCRIPT_DIR/README.md'"
check "README documents current safety net" "grep -q 'deliver 分析层残留' '$SCRIPT_DIR/README.md' && grep -q 'Unicode 全角/零宽绕过规整' '$SCRIPT_DIR/README.md' && grep -q '§3-§5 表格业务行' '$SCRIPT_DIR/README.md' && grep -q '@reasoning.*软提醒' '$SCRIPT_DIR/README.md' && grep -q '知识写后健康检查' '$SCRIPT_DIR/README.md' && grep -q '格式/边界/图谱/session' '$SCRIPT_DIR/README.md'"
check "README ground-check includes source technical and stale-command boundary" "grep -q '格式/来源边界/技术口径边界/陈旧命令引用/过期/缺失/图谱一致性' '$SCRIPT_DIR/README.md' && grep -q '陈旧命令引用' '$SCRIPT_DIR/commands/ground-check.md'"
check "README ground-check routes distill and guards harvest" "grep -q '/distill' '$SCRIPT_DIR/README.md' && grep -q '只有终版 PRD 评审通过并上线落地后才分流到 .*/harvest' '$SCRIPT_DIR/README.md'"
check "public docs document unicode and table source coverage" "grep -q 'Unicode 全角/零宽规整' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '§3-§5 表格业务行' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '知识写后健康检查' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md'"
check "public docs route knowledge health by evidence source" "grep -q '/distill' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '只有终版 PRD 评审通过并上线落地后才走 .*/harvest' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md'"
check "codegraph is documented as optional" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
targets = [root / 'commands/ask.md', root / 'skills/card-draft-pipeline/SKILL.md', root / 'README.md']
bad = []
optional_markers = ('可用时', '如环境', '额外', '辅助', '本地代码上下文', '本地快照')
for path in targets:
    text = path.read_text(errors='ignore')
    for match in re.finditer(r'codegraph', text, flags=re.I):
        start = max(0, match.start() - 80)
        end = min(len(text), match.end() + 120)
        window = text[start:end]
        if not any(marker in window for marker in optional_markers):
            bad.append(f'{path.relative_to(root)}: {window!r}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "ask command confirms before writing gaps" "grep -q '用户确认后才写入' '$SCRIPT_DIR/commands/ask.md' && grep -q '用户确认后记录到 gaps.md' '$SCRIPT_DIR/commands/ask.md' && ! grep -q '知识缺口记录到 gaps.md' '$SCRIPT_DIR/commands/ask.md'"
check "core sync requires confirmation before writes" "grep -q '必须得到用户确认后才能写入 Core 层' '$SCRIPT_DIR/commands/sync-core.md' && grep -q '不得静默写入' '$SCRIPT_DIR/commands/sync-core.md' && grep -q '用户未确认.*不写任何知识库文件' '$SCRIPT_DIR/commands/sync-core.md'"
check "public docs avoid core auto-write wording" "grep -q '变更包批量确认' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '未确认不写入' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && ! grep -q '纯代码事实变更自动更新' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' '$SCRIPT_DIR/docs/superpowers/specs/2026-07-08-knowledge-refresh-and-aggregate-index-design.md' '$SCRIPT_DIR/docs/superpowers/plans/2026-07-09-knowledge-refresh-and-aggregate-index.md'"
check "business-language rule mentions protocol middleware names" "grep -q '协议/中间件/配置中心名称' '$SCRIPT_DIR/AGENTS.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/AGENTS.md' && grep -q '技术去重术语' '$SCRIPT_DIR/AGENTS.md' && grep -q '协议/中间件/配置中心名称' '$SCRIPT_DIR/CLAUDE.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/CLAUDE.md' && grep -q '技术去重术语' '$SCRIPT_DIR/CLAUDE.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/skills/card-prd-writer/SKILL.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/skills/card-prd-reviewer/SKILL.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/knowledge/process/prd-quality-standard.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md' && grep -q '接口字段/英文标识' '$SCRIPT_DIR/skills/card-knowledge-harvest/SKILL.md' && grep -q 'DUCC/配置中心' '$SCRIPT_DIR/skills/card-language-compliance/SKILL.md' && grep -q 'interface field identifiers' '$SCRIPT_DIR/skills/card-language-compliance/SKILL.md' && grep -q 'Technical dedupe wording' '$SCRIPT_DIR/skills/card-language-compliance/SKILL.md'"
check "distill keeps Core priority on conflicts" "grep -q '以 Core 作为当前系统事实' '$SCRIPT_DIR/skills/card-knowledge-distill/SKILL.md' && grep -q '不得用 modules 覆盖 core' '$SCRIPT_DIR/skills/card-knowledge-distill/SKILL.md' && ! grep -q 'modules 可覆盖 core' '$SCRIPT_DIR/skills/card-knowledge-distill/SKILL.md'"
check "failure-mode library uses skill-first wording" "grep -q 'card-\* skills' '$SCRIPT_DIR/knowledge/process/requirement-analysis-spines.md' && ! grep -q '5个现成 agent\|B 阶段 agent 化\|现有 7 条' '$SCRIPT_DIR/knowledge/process/requirement-analysis-spines.md'"
check "pipeline metrics use per-PRD ledger" "grep -q 'docs/prd/{prd_id}/process/metrics.md' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md' && grep -q 'docs/prd/{prd_id}/process/metrics.md' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md' && grep -q 'docs/prd/{prd_id}/process/metrics.md' '$SCRIPT_DIR/skills/card-deliver-pipeline/SKILL.md' && ! grep -R 'process/metrics.md' '$SCRIPT_DIR/commands' '$SCRIPT_DIR/skills' '$SCRIPT_DIR/knowledge/process' --include='*.md' | grep -v 'docs/prd/{prd_id}/process/metrics.md'"
check "harvest gate requires上线落地" "grep -q '已评审通过且上线落地' '$SCRIPT_DIR/commands/harvest.md' && grep -q '已评审通过且已上线落地' '$SCRIPT_DIR/skills/card-knowledge-harvest/SKILL.md' && grep -q '评审通过并上线落地后' '$SCRIPT_DIR/CLAUDE.md' && grep -q '评审通过并上线落地后' '$SCRIPT_DIR/README.md' && grep -q '评审通过并上线落地后' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md'"
check "public workflow docs do not connect deliver directly to harvest" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
targets = [root / 'docs' / 'sharing-brd-to-prd.md', root / 'docs' / 'sharing-flow.mmd', root / 'docs' / 'workflow.mmd']
bad = []
for path in targets:
    text = path.read_text(errors='ignore')
    if 'FINAL --> HARVEST' in text or 'V3 --> V5' in text:
        bad.append(str(path.relative_to(root)))
    if '/harvest 知识采集' in text and '上线落地' not in text:
        bad.append(f'{path.relative_to(root)} missing上线落地 guard')
    if '/harvest 知识采集' in text and 'PM 主动发起' not in text:
        bad.append(f'{path.relative_to(root)} missing PM proactive trigger guard')
    for match in re.finditer(r'subgraph\s+(?:Phase3|DELIVER)\[[^\n]*?/deliver[^\n]*?\](.*?)(?:\n\s*end\b)', text, flags=re.S):
        if '/harvest' in match.group(1) or 'HARVEST' in match.group(1):
            bad.append(f'{path.relative_to(root)} keeps harvest inside deliver subgraph')
    if '/harvest 知识采集' in text and '上线后知识治理' not in text:
        bad.append(f'{path.relative_to(root)} missing post-launch governance subgraph')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "active skill docs use formal draft path wording" "! grep -R 'draft/v\\*.md' '$SCRIPT_DIR/skills' --include='SKILL.md'"
check "active markdown local links resolve" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
targets = [
    root / 'README.md',
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / 'docs' / 'sharing-brd-to-prd.md',
    *sorted((root / 'commands').glob('*.md')),
    *sorted((root / 'skills').glob('*/SKILL.md')),
    *sorted((root / 'knowledge' / 'domain').glob('*.md')),
    *sorted((root / 'knowledge' / 'judgment-cards').glob('*.md')),
    *sorted((root / 'knowledge' / 'process').glob('*.md')),
    *sorted((root / 'knowledge' / 'templates').glob('*.md')),
    *sorted((root / 'knowledge' / '_meta').glob('*.md')),
]
bad = []
pattern = re.compile(r'!\[[^\]]*\]\(([^)]+)\)|(?<!!)\[[^\]]+\]\(([^)]+)\)')
for path in targets:
    text = path.read_text(errors='ignore')
    for match in pattern.finditer(text):
        target = match.group(1) or match.group(2)
        if '://' in target or target.startswith('#') or target.startswith('mailto:'):
            continue
        local_target = target.split('#', 1)[0]
        if local_target and not (path.parent / local_target).exists():
            bad.append(f'{path.relative_to(root)} -> {target}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "active bare file references resolve" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
scan_roots = [
    root / 'commands',
    root / 'skills',
    root / 'README.md',
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / 'docs/sharing-brd-to-prd.md',
    root / 'docs/workflow.mmd',
    root / 'docs/sharing-flow.mmd',
    root / 'knowledge/process',
    root / 'knowledge/templates',
    root / 'knowledge/domain',
    root / 'knowledge/judgment-cards',
    root / 'knowledge/_meta',
    root / 'rules',
    root / 'hooks/hooks.json',
]
files = []
for item in scan_roots:
    if not item.exists():
        continue
    if item.is_file():
        files.append(item)
    else:
        files.extend(path for path in item.rglob('*') if path.is_file() and '_deprecated' not in path.parts)

path_re = re.compile(r'(?<![A-Za-z0-9_./-])((?:knowledge|docs|commands|skills|hooks|rules|process|agents|tests)/[A-Za-z0-9_./{}*\\-]+\\.(?:md|sh|json|mmd|js|yaml))')
missing = []
for path in files:
    text = path.read_text(errors='ignore')
    for match in path_re.finditer(text):
        raw = match.group(1).strip(chr(96)).strip('.,;:，。；：')
        if any(token in raw for token in ('{', '*', '...')):
            continue
        if not (root / raw).exists():
            missing.append(f'{path.relative_to(root)} -> {raw}')

if missing:
    print('\n'.join(sorted(set(missing))))
    raise SystemExit(1)
PY"
check "public flow diagrams include type routing" "grep -q '判需求类型' '$SCRIPT_DIR/docs/sharing-flow.mmd' && grep -q '判需求类型' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '按需求类型选择骨架' '$SCRIPT_DIR/docs/workflow.mmd' && grep -q '知识写后健康检查' '$SCRIPT_DIR/docs/workflow.mmd'"
check "public flow routes extract through design" "grep -q '进入 Phase 1.5' '$SCRIPT_DIR/docs/sharing-flow.mmd' && grep -q 'PHASE15_READY --> DIM' '$SCRIPT_DIR/docs/sharing-flow.mmd' && grep -q '可进入 Phase 1.5 (/design)' '$SCRIPT_DIR/commands/design.md' && ! grep -q 'DELEGATE --> PHASE2_READY\|PM_ANS -->|问题清零| PHASE2_READY' '$SCRIPT_DIR/docs/sharing-flow.mmd'"
check "public docs do not reference nonexistent interview skill" "! grep -R 'knowledge-interview' '$SCRIPT_DIR/README.md' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' '$SCRIPT_DIR/docs'/*.mmd"
check "sharing guide uses current skill/plugin wording" "grep -q 'Claude Code / Codex 兼容环境' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q 'RealPRD 项目内 .*card-.* skills' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q 'AGENTS.md / CLAUDE.md' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && ! grep -q 'Superpowers skill 辅助处理' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md'"
check "sharing guide update-path count matches table" "grep -q '知识库有 6 种更新/维护路径' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && ! grep -q '知识库有 7 种更新路径' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md'"
check "sharing guide keeps PRD correction knowledge boundary" "grep -q 'draft/corrections.md' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '候选规则清单' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q 'PM 明确确认' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q 'CORRECTIONS\[记录 corrections.md + 候选规则\]' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q 'CORRECTIONS\[记录 corrections.md + 候选规则\]' '$SCRIPT_DIR/docs/sharing-flow.mmd' && ! grep -q 'PM_REVIEW -->|有纠错| LEARN' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' '$SCRIPT_DIR/docs/sharing-flow.mmd'"
check "sharing guide current flow avoids old fixed-count gates" "grep -q '模块维度 + 失效模式库 + 类型因子扫描' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '模块维度 + 失效模式库 + 类型因子扫描' '$SCRIPT_DIR/docs/sharing-flow.mmd' && grep -q '共享 PRD 技术词扫描器' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && ! grep -q 'SPLIT{5 维度拆分检查}\|SIGNAL\[5 类模糊信号扫描\]\|FILTER{7 项已知检查' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' '$SCRIPT_DIR/docs/sharing-flow.mmd'"
check "no active agent markdown files outside _deprecated" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR') / 'agents'
active = [p for p in root.glob('*.md') if p.name != 'README.md']
if active:
    print('\n'.join(str(p) for p in active))
    raise SystemExit(1)
PY"

echo ""
echo "--- Existing skill directories ---"
check "all skill directories contain SKILL.md" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR') / 'skills'
missing = [str(path) for path in sorted(root.iterdir()) if path.is_dir() and not (path / 'SKILL.md').is_file()]
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY"
check "all active skills have frontmatter names" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR') / 'skills'
bad = []
for path in sorted(root.glob('*/SKILL.md')):
    text = path.read_text(errors='ignore')
    if not text.startswith('---'):
        bad.append(f'{path}: missing frontmatter')
        continue
    header = text.split('---', 2)[1]
    match = re.search(r'^name:\s*(\S+)', header, flags=re.M)
    if not match:
        bad.append(f'{path}: missing name')
    elif match.group(1) != path.parent.name:
        bad.append(f'{path}: name={match.group(1)} dir={path.parent.name}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "all active skills have discovery metadata" "python3 - <<'PY'
from pathlib import Path
import json
import re

root = Path('$SCRIPT_DIR') / 'skills'
errors = []
for path in sorted(root.glob('*/SKILL.md')):
    text = path.read_text(errors='ignore')
    if not text.startswith('---\n') or '\n---\n' not in text[4:]:
        errors.append(f'{path}: missing frontmatter fences')
        continue
    header = text.split('---', 2)[1]
    for key in ('name', 'description', 'when_to_use', 'allowed-tools'):
        if not re.search(rf'^{re.escape(key)}:', header, flags=re.M):
            errors.append(f'{path}: missing {key}')
    match = re.search(r'^allowed-tools:\s*(\[.*\])\s*$', header, flags=re.M)
    if not match:
        errors.append(f'{path}: allowed-tools must be a JSON array')
        continue
    try:
        tools = json.loads(match.group(1))
    except Exception as exc:
        errors.append(f'{path}: invalid allowed-tools JSON: {exc}')
        continue
    if not isinstance(tools, list) or not all(isinstance(tool, str) for tool in tools):
        errors.append(f'{path}: invalid allowed-tools values')
if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
PY"
for skill in \
  card-knowledge-loader card-knowledge-distill card-extract-pipeline card-draft-pipeline card-deliver-pipeline \
  card-solution-design card-solution-reviewer \
  card-prd-writer card-prd-reviewer card-language-compliance card-completeness-checker \
  card-prd-thinking-extractor card-question-router \
  card-rule-learning card-rule-graduation card-knowledge-harvest card-chat-intake \
  card-chat-parser card-distill-extractor card-ground-check card-scope-filter \
  card-brd-logic-critic card-reality-gap-checker; do
  check "$skill exists" "test -f '$SCRIPT_DIR/skills/$skill/SKILL.md'"
done

echo ""
echo "--- Reality grounding wiring ---"
check "extract command names grounding step" "grep -q '现状接地与合理性判断' '$SCRIPT_DIR/commands/extract.md'"
check "extract pipeline has Step 4.5" "grep -q 'Step 4.5: 现状接地与合理性判断' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md'"
check "extract pipeline scans failure-mode library" "grep -q 'Step 2.5b: 失效模式库扫描' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md' && grep -q 'knowledge/process/requirement-analysis-spines.md' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md' && grep -q '破坏半径' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md' && grep -q '业务可答性分流' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md'"
check "extract pipeline calls brd critic" "grep -q 'card-brd-logic-critic' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md'"
check "extract pipeline calls reality gap checker" "grep -q 'card-reality-gap-checker' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md'"
check "knowledge-loader loads reality-grounding for Phase 1" "grep -q 'knowledge/process/reality-grounding.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "knowledge-loader exposes failure-mode library" "grep -q 'knowledge/process/requirement-analysis-spines.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'Phase 1 失效模式库' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "knowledge-loader exposes design feature-list template" "grep -q '/design' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q 'knowledge/templates/feature-list-template.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "knowledge-loader loads judgment cards first" "grep -q 'knowledge/judgment-cards/README.md' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md' && grep -q '判断卡.*Core/源码' '$SCRIPT_DIR/skills/card-knowledge-loader/SKILL.md'"
check "reality-grounding source exists" "test -f '$SCRIPT_DIR/knowledge/process/reality-grounding.md'"
check "failure-mode library source exists" "test -f '$SCRIPT_DIR/knowledge/process/requirement-analysis-spines.md'"
check "judgment-cards index exists" "test -f '$SCRIPT_DIR/knowledge/judgment-cards/README.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

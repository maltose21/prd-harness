#!/usr/bin/env bash
# Test: pack.yaml / asset-index discoverability and critical graph validator wiring
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0
FAIL=0

check() {
  local desc="$1" cmd="$2"
  local tmp
  tmp="$(mktemp)"
  printf '%s\n' "$cmd" > "$tmp"
  if bash "$tmp" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
  rm -f "$tmp"
}

echo "=== Test Suite: pack consistency ==="

echo ""
echo "--- Plugin manifests ---"
check "Codex manifest follows official schema and exposes all skills" "python3 - <<'PY'
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import yaml

root = Path('$ROOT')
errors = []
path = root / '.codex-plugin' / 'plugin.json'
if not path.is_file():
    errors.append('missing .codex-plugin/plugin.json')
else:
    manifest = json.loads(path.read_text(encoding='utf-8'))
    allowed = {'id', 'name', 'version', 'description', 'skills', 'apps', 'mcpServers', 'interface', 'author', 'homepage', 'repository', 'license', 'keywords'}
    extra = sorted(set(manifest) - allowed)
    if extra:
        errors.append(f'.codex-plugin/plugin.json has unsupported fields: {extra}')
    if str(manifest.get('skills', '')).rstrip('/') not in {'skills', './skills'}:
        errors.append('.codex-plugin/plugin.json skills must resolve to ./skills/')
    interface = manifest.get('interface') or {}
    for key in ['displayName', 'shortDescription', 'longDescription', 'developerName', 'category', 'defaultPrompt']:
        if not isinstance(interface.get(key), str) or not interface.get(key).strip():
            errors.append(f'.codex-plugin/plugin.json missing interface.{key}')
    caps = interface.get('capabilities')
    if not isinstance(caps, list) or not caps:
        errors.append('.codex-plugin/plugin.json interface.capabilities must be a non-empty list')

    validator_candidates = []
    codex_home = os.environ.get('CODEX_HOME')
    if codex_home:
        validator_candidates.append(Path(codex_home) / 'skills' / '.system' / 'plugin-creator' / 'scripts' / 'validate_plugin.py')
    validator_candidates.append(Path.home() / '.codex' / 'skills' / '.system' / 'plugin-creator' / 'scripts' / 'validate_plugin.py')
    validator = next((candidate for candidate in validator_candidates if candidate.is_file()), None)
    if validator is not None:
        result = subprocess.run([sys.executable, str(validator), str(root)], text=True, capture_output=True)
        if result.returncode != 0:
            errors.append('official Codex plugin validator failed:\n' + result.stdout + result.stderr)

skill_bridge = root / 'skills'
real_skills = sorted(
    path.parent.name
    for base in [root / 'common' / 'skills', root / 'domains' / 'finance' / 'skills']
    for path in base.glob('*/SKILL.md')
)
bridged = sorted(path.name for path in skill_bridge.iterdir() if path.is_dir()) if skill_bridge.is_dir() else []
if bridged != real_skills:
    errors.append(f'root skills/ bridge mismatch: expected {real_skills}, got {bridged}')
for name in real_skills:
    bridge_dir = skill_bridge / name
    bridge = bridge_dir / 'SKILL.md'
    if bridge_dir.is_symlink():
        errors.append(f'root skills bridge must use real directories, not symlink dirs: {bridge_dir.relative_to(root)}')
    if not bridge.is_file() or bridge.is_symlink():
        errors.append(f'root skills bridge missing SKILL.md for {name}')
        continue
    bridge_text = bridge.read_text(encoding='utf-8')
    tick = chr(96)
    canonical_match = re.search(r'Canonical source: ' + tick + r'([^' + tick + r']+)' + tick, bridge_text)
    if not canonical_match:
        errors.append(f'root skills bridge missing canonical pointer for {name}')
        continue
    canonical = root / canonical_match.group(1)
    if not canonical.is_file():
        errors.append(f'root skills bridge canonical missing for {name}: {canonical_match.group(1)}')
        continue
    if '先读取 canonical source' not in bridge_text:
        errors.append(f'root skills bridge must instruct reading canonical source for {name}')
    source_text = canonical.read_text(encoding='utf-8')
    if not source_text.startswith('---') or not bridge_text.startswith('---'):
        errors.append(f'root skills bridge/source missing frontmatter for {name}')
        continue
    source_fm = source_text.split('---', 2)[1].strip()
    bridge_fm = bridge_text.split('---', 2)[1].strip()
    if source_fm != bridge_fm:
        errors.append(f'root skills bridge frontmatter drift for {name}')
    bridge_meta = yaml.safe_load(bridge_fm) or {}
    tools = bridge_meta.get('allowed-tools') or bridge_meta.get('tools')
    if tools is not None and 'Read' not in tools:
        errors.append(f'root skills bridge cannot read canonical source for {name}: tools={tools}')

legacy = root / '.claude-plugin' / 'plugin.json'
if not legacy.is_file():
    errors.append('missing .claude-plugin/plugin.json')
else:
    legacy_manifest = json.loads(legacy.read_text(encoding='utf-8'))
    for key in ['skills', 'agents', 'commands']:
        for rel in legacy_manifest.get(key, []) or []:
            if not (root / rel).exists():
                errors.append(f'.claude-plugin/plugin.json {key} path missing: {rel}')
    hooks = legacy_manifest.get('hooks')
    if not hooks or not (root / hooks).is_file():
        errors.append('.claude-plugin/plugin.json hooks path missing')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "legacy Claude settings allow component tools" "python3 - <<'PY'
from pathlib import Path
import json
import re
import sys
import yaml

root = Path('$ROOT')
errors = []
settings_path = root / '.claude' / 'settings.json'
if not settings_path.is_file():
    errors.append('.claude/settings.json missing')
else:
    settings = json.loads(settings_path.read_text(encoding='utf-8'))
    allowed = set(((settings.get('permissions') or {}).get('allow') or []))
    allowed_base = {item.split('(', 1)[0] for item in allowed}
    used = set()
    component_files = (
        sorted((root / 'common' / 'commands').glob('*.md'))
        + sorted((root / 'domains' / 'finance' / 'commands').glob('*.md'))
        + sorted((root / 'common' / 'skills').glob('*/SKILL.md'))
        + sorted((root / 'domains' / 'finance' / 'skills').glob('*/SKILL.md'))
        + sorted((root / 'common' / 'agents').glob('*.md'))
        + sorted((root / 'domains' / 'finance' / 'agents').glob('*.md'))
    )
    for path in component_files:
        text = path.read_text(encoding='utf-8')
        if not text.startswith('---') or text.count('---') < 2:
            continue
        frontmatter = yaml.safe_load(text.split('---', 2)[1]) or {}
        for tool in frontmatter.get('allowed-tools') or []:
            used.add(tool)
        for tool in frontmatter.get('tools') or []:
            used.add(tool)
    missing = sorted(tool for tool in used if tool != 'Bash' and tool not in allowed_base)
    if missing:
        errors.append(f'.claude/settings.json missing tools used by commands/skills: {missing}')
    if 'Bash' in used and 'Bash' not in allowed_base:
        errors.append('.claude/settings.json must allow at least scoped Bash(...) entries because components use Bash')
    required_bash_patterns = [
        'Bash(git *)',
        'Bash(find *)',
        'Bash(grep *)',
        'Bash(bash *)',
        'Bash(python3 *)',
        'Bash(pandoc *)',
        'Bash(unzip *)',
        'Bash(open *)',
        'Bash(curl *)',
        'Bash(lsof *)',
        'Bash(nvm *)',
        'Bash(npm *)',
        'Bash(node *)',
        'Bash(npx *)',
        'Bash(playwright *)',
        'Bash(cd *)',
        'Bash(codegraph *)',
    ]
    for pattern in required_bash_patterns:
        if pattern not in allowed:
            errors.append(f'.claude/settings.json missing documented Bash allowance: {pattern}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Pack index consistency ---"
check "asset-index and pack.yaml are discoverable" "python3 - <<'PY'
from pathlib import Path
import re
import sys
import yaml

root = Path('$ROOT')
errors = []

def load_yaml(path):
    try:
        return yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    except Exception as exc:
        errors.append(f'{path}: YAML parse failed: {exc}')
        return {}

asset = load_yaml(root / 'asset-index.yaml')
asset_pack_paths = {item['path'] for item in asset.get('packs', [])}
actual_pack_paths = {
    str(path.parent.relative_to(root))
    for path in root.glob('**/pack.yaml')
    if '.git' not in path.parts
}

if asset_pack_paths != actual_pack_paths:
    errors.append(f'asset-index packs mismatch: asset={sorted(asset_pack_paths)} actual={sorted(actual_pack_paths)}')

for item in asset.get('packs', []):
    pack_path = root / item['path'] / 'pack.yaml'
    pack = load_yaml(pack_path)
    if item.get('version') != pack.get('version'):
        errors.append(f'{pack_path}: version mismatch asset-index={item.get("version")} pack={pack.get("version")}')

for item in asset.get('pipelineTemplates', []):
    if not (root / item['path']).is_file():
        errors.append(f'pipeline template missing: {item["path"]}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "core asset directories contain no OS junk files" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
for base in ['common', 'domains', 'applications', 'node-contracts', 'pipeline-templates', '_meta', 'tests']:
    for path in (root / base).rglob('*'):
        if path.name in {'.DS_Store', 'Thumbs.db'}:
            errors.append(str(path.relative_to(root)))

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Meta registry consistency ---"
check "source registry and freshness use current 23-repo code-context scope" "python3 - <<'PY'
from pathlib import Path
import re
import sys
import yaml

root = Path('$ROOT')
errors = []
source_registry = (root / '_meta' / 'source-registry.yaml').read_text(encoding='utf-8')
if '合计23仓' not in source_registry:
    errors.append('_meta/source-registry.yaml missing total 23-repo wording')
if '卫星19仓' not in source_registry:
    errors.append('_meta/source-registry.yaml missing satellite 19-repo wording')
if 'architecture/subsystem-registry.md' not in source_registry:
    errors.append('_meta/source-registry.yaml missing subsystem registry pointer')

freshness = yaml.safe_load((root / '_meta' / 'freshness.yaml').read_text(encoding='utf-8')) or {}
code_targets = ((freshness.get('targets') or {}).get('code_context') or [])
if 'domains/finance/knowledge/architecture/code-context/' not in code_targets:
    errors.append('_meta/freshness.yaml code_context targets do not include full code-context directory')

code_context_dir = root / 'domains' / 'finance' / 'knowledge' / 'architecture' / 'code-context'
code_context_repos = sorted(path.name for path in code_context_dir.glob('*.md') if path.name != 'index.md')
if len(code_context_repos) != 23:
    errors.append(f'code-context repo file count must be 23, got {len(code_context_repos)}: {code_context_repos}')
for required_repo in ['jd-sep.md', 'fin-point-mall.md', 'point-shop-sep.md', 'point-shop-sep-score.md', 'jingbean-core.md', 'jifen-soa.md']:
    if required_repo not in code_context_repos:
        errors.append(f'code-context missing required repo summary: {required_repo}')

architecture_targets = ((freshness.get('targets') or {}).get('architecture') or [])
for required in [
    'domains/finance/knowledge/architecture/',
    'domains/finance/knowledge/architecture/subsystem-registry.md',
    'domains/finance/knowledge/architecture/_aggregate/',
    'domains/finance/knowledge/architecture/scripts/validate-capability-graph.py',
]:
    if required not in architecture_targets:
        errors.append(f'_meta/freshness.yaml architecture targets missing {required}')

frontend_targets = ((freshness.get('targets') or {}).get('frontend_context') or [])
for required in [
    'domains/finance/knowledge/architecture/frontend-context/',
    'domains/finance/knowledge/architecture/frontend-context/design-tokens.md',
]:
    if required not in frontend_targets:
        errors.append(f'_meta/freshness.yaml frontend_context targets missing {required}')

if '/refresh' in (root / '_meta' / 'freshness.yaml').read_text(encoding='utf-8'):
    errors.append('_meta/freshness.yaml still references removed /refresh command')

for relpath in code_targets + architecture_targets + frontend_targets:
    target = root / relpath
    if relpath.endswith('/'):
        if not target.is_dir():
            errors.append(f'_meta/freshness.yaml missing directory target: {relpath}')
    elif not target.is_file():
            errors.append(f'_meta/freshness.yaml missing file target: {relpath}')

kb_status = (root / '_meta' / 'kb-status.md').read_text(encoding='utf-8')
if 'capability-graph.yaml(34能力)' not in kb_status:
    errors.append('_meta/kb-status.md capability-graph count is not 34')
if '京豆生态卫星19仓；与 sep 核心4仓合计23仓' not in kb_status:
    errors.append('_meta/kb-status.md missing satellite/core repo split wording')

# Freshness false-green guard: a source past its TTL must not still be shown as ✅.
# The SessionStart prompt independently computes TTL, but the status table is what users see
# first; keeping stale rows green has repeatedly hidden code-context/front-end drift.
from datetime import date, datetime
today = date.today()
for line in kb_status.splitlines():
    if not line.startswith('|') or '---' in line or '知识源' in line:
        continue
    cols = [col.strip() for col in line.strip('|').split('|')]
    if len(cols) < 5:
        continue
    name, _count, updated, ttl, status = cols[:5]
    if '不过期' in ttl or 'never' in ttl.lower():
        continue
    m = re.search(r'(20\d{2}-\d{2}-\d{2})', updated)
    if not m:
        continue
    age_days = (today - datetime.strptime(m.group(1), '%Y-%m-%d').date()).days
    ttl_days = 180 if '180' in ttl else 30 if '30' in ttl else None
    if ttl_days is not None and age_days > ttl_days and status.startswith('✅'):
        errors.append(f'_meta/kb-status.md stale row still green: {name} updated={updated} ttl={ttl} age={age_days} status={status}')

capability_graph_path = root / 'domains' / 'finance' / 'knowledge' / 'architecture' / 'capability-graph.yaml'
capability_graph_text = capability_graph_path.read_text(encoding='utf-8')
capability_graph = yaml.safe_load(capability_graph_text) or {}
capabilities = capability_graph.get('capabilities') or {}
declared_total = (capability_graph.get('meta') or {}).get('total_capabilities')
if declared_total != len(capabilities):
    errors.append(f'capability-graph.yaml total_capabilities={declared_total} but actual={len(capabilities)}')
for stale in ['33 条全铺', 'graph 覆盖 33 条能力']:
    if stale in capability_graph_text:
        errors.append(f'capability-graph.yaml contains stale capability count wording: {stale}')
    draft_skill = (root / 'common' / 'skills' / 'sep-draft-pipeline' / 'SKILL.md').read_text(encoding='utf-8')
    if stale in draft_skill:
        errors.append(f'common/skills/sep-draft-pipeline/SKILL.md contains stale capability count wording: {stale}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "pack entries point to existing files" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
errors = []

def load(path):
    return yaml.safe_load(path.read_text(encoding='utf-8')) or {}

def target(base, kind, name):
    if kind == 'knowledge':
        return base / 'knowledge' / name
    if kind == 'templates':
        return base / 'templates' / name
    if kind == 'skills':
        return base / 'skills' / name / 'SKILL.md'
    if kind == 'agents':
        return base / 'agents' / f'{name}.md'
    if kind == 'commands':
        return base / 'commands' / f'{name}.md'
    if kind == 'rules':
        return base / 'rules' / f'{name}.local.md'
    return None

for pack_path in root.glob('**/pack.yaml'):
    if '.git' in pack_path.parts:
        continue
    pack = load(pack_path)
    base = pack_path.parent
    contains = pack.get('contains', {}) or {}
    for kind, names in contains.items():
        if kind == 'hooks':
            hook_path = base / names
            if not hook_path.is_file():
                errors.append(f'{pack_path}: hooks missing {names}')
            continue
        if not isinstance(names, list):
            continue
        for name in names:
            path = target(base, kind, name)
            if path and not path.is_file():
                errors.append(f'{pack_path}: contains.{kind} missing {name} -> {path.relative_to(root)}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "discoverable assets are listed in packs" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
errors = []

def listed(pack_path, kind):
    data = yaml.safe_load(pack_path.read_text(encoding='utf-8')) or {}
    return set((data.get('contains', {}) or {}).get(kind, []) or [])

def require_all(pack_path, kind, expected):
    actual = listed(pack_path, kind)
    missing = sorted(set(expected) - actual)
    if missing:
        errors.append(f'{pack_path.relative_to(root)} missing contains.{kind}: {missing}')

common = root / 'common' / 'pack.yaml'
finance = root / 'domains' / 'finance' / 'pack.yaml'

require_all(common, 'knowledge', [p.name for p in (root / 'common' / 'knowledge').glob('*.md')])
require_all(common, 'templates', [p.name for p in (root / 'common' / 'templates').glob('*.md')])
require_all(common, 'skills', [p.parent.name for p in (root / 'common' / 'skills').glob('*/SKILL.md')])
require_all(common, 'agents', [p.stem for p in (root / 'common' / 'agents').glob('*.md')])
require_all(common, 'commands', [p.stem for p in (root / 'common' / 'commands').glob('*.md')])
require_all(common, 'rules', [p.name.removesuffix('.local.md') for p in (root / 'common' / 'rules').glob('*.local.md')])

require_all(finance, 'knowledge', [p.name for p in (root / 'domains' / 'finance' / 'knowledge').glob('*.md')])
require_all(finance, 'templates', [p.name for p in (root / 'domains' / 'finance' / 'templates').glob('*.md')])
require_all(finance, 'skills', [p.parent.name for p in (root / 'domains' / 'finance' / 'skills').glob('*/SKILL.md')])
require_all(finance, 'agents', [p.stem for p in (root / 'domains' / 'finance' / 'agents').glob('*.md')])
require_all(finance, 'commands', [p.stem for p in (root / 'domains' / 'finance' / 'commands').glob('*.md')])

architecture_required = [
    'architecture/' + str(path.relative_to(root / 'domains' / 'finance' / 'knowledge' / 'architecture'))
    for path in (root / 'domains' / 'finance' / 'knowledge' / 'architecture').rglob('*')
    if path.is_file() and path.suffix in {'.md', '.yaml', '.py'}
]
require_all(finance, 'knowledge', architecture_required)

for pack_path in (root / 'applications').glob('*/pack.yaml'):
    module = pack_path.parent
    require_all(pack_path, 'knowledge', [p.name for p in (module / 'knowledge').glob('*.md')])

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Rule drift guards ---"
check "AGENTS.md and CLAUDE.md stay in sync" "cmp -s '$ROOT/AGENTS.md' '$ROOT/CLAUDE.md'"

check "PRD question limit is one-question across core wiring" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []

stale_patterns = [
    '最多问 PM 3',
    '最多问 3',
    '最多 3 个',
    '全流程最多问 3',
    '最关键 3 名',
    '≤3 个问',
    '3 是上限不是配额',
    '单轮≤5',
    '单轮 ≤ 5',
    '问题 ≤ 5',
    '超过 5 个分批',
    '禁止自行推断',
    '必须生成 ' + chr(96) + '[产品]' + chr(96) + ' 追问',
    '当场追问，等 PM 回答后才能写入 PRD',
    '不能直接定稿',
    '每字段有 [from:xxx] 或 ⚠️[需确认]',
    '边界/异常不推断，生成追问',
    '边界模糊 → 生成 [产品] 追问',
    '5维验证全通过',
    '问题清零（[产品]问题全部回答后',
    '待训练校准',
    '卡中台血统的占位',
    '从卡中台移植的占位',
    '框架就从"卡中台血统"校准成"积分商城血统"',
    'codegraph_explore',
    'codegraph_callers/callees',
    'codegraph_impact',
    '状态机写法要求',
]
scan_roots = [
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / 'common',
    root / 'domains',
    root / 'node-contracts',
    root / 'pipeline-templates',
]

for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*'))
    for path in paths:
        if not path.is_file() or path.suffix not in {'.md', '.yaml', '.yml', '.json'}:
            continue
        if 'metrics.json' in path.name:
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for pattern in stale_patterns:
            if pattern in text:
                errors.append(f'{path.relative_to(root)} contains stale question-limit pattern: {pattern}')

required = {
    'AGENTS.md': '只准问 PM 一个最关键的问题',
    'CLAUDE.md': '只准问 PM 一个最关键的问题',
    'common/knowledge/prd-process-rules.md': '整个 PRD 流程（extract→design(按需)→draft→prototype→deliver）只保留 1 个最关键问题',
    'common/skills/sep-extract-pipeline/SKILL.md': '只准问 PM 1 个最关键',
    'common/skills/sep-draft-pipeline/SKILL.md': '产品阻塞收敛',
    'common/commands/draft.md': '产品阻塞已收敛',
    'common/commands/extract.md': '产品阻塞清零',
    'domains/finance/skills/sep-extract-reviewer/SKILL.md': 'extract 产品阻塞清零',
    'domains/finance/skills/sep-solution-design/SKILL.md': '全流程只准问 1 个',
}
for rel, phrase in required.items():
    text = (root / rel).read_text(encoding='utf-8', errors='ignore')
    plain_text = text.replace(chr(96), '')
    if phrase not in text and phrase not in plain_text:
        errors.append(f'{rel} missing one-question guard phrase: {phrase}')

ask_tool_required = {
    'AGENTS.md': ['Codex 环境用 ' + chr(96) + 'request_user_input' + chr(96), 'Claude Code 环境用 ' + chr(96) + 'AskUserQuestion' + chr(96)],
    'CLAUDE.md': ['Codex 环境用 ' + chr(96) + 'request_user_input' + chr(96), 'Claude Code 环境用 ' + chr(96) + 'AskUserQuestion' + chr(96)],
    'common/skills/sep-extract-pipeline/SKILL.md': ['Codex 环境用 ' + chr(96) + 'request_user_input' + chr(96), 'Claude Code 环境用 ' + chr(96) + 'AskUserQuestion' + chr(96), '当场调交互提问工具'],
}
for rel, phrases in ask_tool_required.items():
    text = (root / rel).read_text(encoding='utf-8', errors='ignore')
    for phrase in phrases:
        if phrase not in text:
            errors.append(f'{rel} missing Codex/Claude ask-tool mapping phrase: {phrase}')

thinking_extractor = (root / 'domains/finance/skills/sep-prd-thinking-extractor/SKILL.md').read_text(encoding='utf-8', errors='ignore')
for phrase in ['已用 33 篇积分商城历史 PRD 训练校准', '18 篇 plus 生活服务包材料深化', '前沿思维指针', '成熟增量晋升回框架']:
    if phrase not in thinking_extractor:
        errors.append(f'domains/finance/skills/sep-prd-thinking-extractor/SKILL.md missing trained-framework phrase: {phrase}')

for rel in ['AGENTS.md', 'CLAUDE.md']:
    text = (root / rel).read_text(encoding='utf-8', errors='ignore')
    for phrase in ['D9字段级/可开工度', 'backend-logic-checklists替代清单']:
        if phrase not in text:
            errors.append(f'{rel} missing reviewer D9 overview phrase: {phrase}')
    if 'PostToolUse/Edit|MultiEdit|Write溯源反馈' not in text:
        errors.append(f'{rel} missing current source-annotation hook matcher wording')
    if '真实目录+canonical 指针，不用 symlink' not in text:
        errors.append(f'{rel} missing Codex skills bridge real-directory guidance')
    if 'extract-reviewer**（extract 清单独立审核 skill 接线校验，43 断言）' not in text:
        errors.append(f'{rel} missing current extract-reviewer assertion count')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "root workflow overview matches pipeline truth" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
stale_patterns = [
    'points-prd-flow-v1：extract→draft→prototype→deliver',
    'program: harvest/distill/intake/learn/ground-check/ask）',
]
required = [
    'extract→design(按需)→draft→prototype→deliver',
    'program: sync-core/harvest/distill/intake/learn/ground-check/ask',
]
for rel in ['AGENTS.md', 'CLAUDE.md']:
    text = (root / rel).read_text(encoding='utf-8')
    for pattern in stale_patterns:
        if pattern in text:
            errors.append(f'{rel} contains stale workflow overview: {pattern}')
    for phrase in required:
        if phrase not in text:
            errors.append(f'{rel} missing workflow overview phrase: {phrase}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "README and asset index use current workflow wording" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
stale_patterns = ['追问四方路由', 'PRD 三阶段流水线 skills']
scan_files = ['common/README.md', 'domains/finance/README.md', 'asset-index.yaml']
for rel in scan_files:
    text = (root / rel).read_text(encoding='utf-8')
    for pattern in stale_patterns:
        if pattern in text:
            errors.append(f'{rel} contains stale workflow wording: {pattern}')

required = {
    'common/README.md': ['三方问题路由', 'design/prototype/sync-core 是 finance 域扩展节点'],
    'asset-index.yaml': ['extract/draft/deliver 基础流水线 skills'],
}
for rel, phrases in required.items():
    text = (root / rel).read_text(encoding='utf-8')
    for phrase in phrases:
        if phrase not in text:
            errors.append(f'{rel} missing current workflow wording: {phrase}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "source annotation supports self-decided defaults" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
required = {
    'AGENTS.md': ['⚠️ [代拍决策:产品]', '无来源先过自决闸'],
    'CLAUDE.md': ['⚠️ [代拍决策:产品]', '无来源先过自决闸'],
    'common/knowledge/source-annotation-standard.md': ['⚠️ [代拍决策:产品]', '先查代码/知识库/历史决策', '新鲜度约束', '过期知识待复核'],
    'common/rules/source-annotation.local.md': ['⚠️ [代拍决策:产品]', '真不可自决且进入唯一产品问题', '过期知识待复核'],
    'common/knowledge/prd-standard.md': ['[代拍决策', '不能直接甩待确认'],
    'common/templates/prd-draft-template.md': ['[产品] 唯一当场问题 / 代拍决策'],
    'common/skills/sep-prd-writer/SKILL.md': ['先过自决优先闸', '⚠️ [代拍决策:产品]'],
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': ['⚠️ [代拍决策:产品]', 'single allowed'],
}
for rel, phrases in required.items():
    text = (root / rel).read_text(encoding='utf-8')
    for phrase in phrases:
        if phrase not in text:
            errors.append(f'{rel} missing self-decision source phrase: {phrase}')

stale_patterns = [
    '[待PM确认] + 候选方案',
    '边界/异常未经 PM 确认',
    'PM 未回复追问',
    '没有明确来源的内容必须标记为 ' + chr(96) + '⚠️ [需确认:产品]' + chr(96),
]
scan_files = ['common/knowledge/prd-standard.md', 'common/rules/source-annotation.local.md', 'common/templates/prd-draft-template.md']
for rel in scan_files:
    text = (root / rel).read_text(encoding='utf-8')
    for pattern in stale_patterns:
        if pattern in text:
            errors.append(f'{rel} contains stale no-source fallback wording: {pattern}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "PRD file rules target the correct phases" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []

output_rule = (root / 'common/rules/prd-output-format.local.md').read_text(encoding='utf-8')
source_rule = (root / 'common/rules/source-annotation.local.md').read_text(encoding='utf-8')

if 'pattern: docs/prd/.*/draft/v[0-9]+\\.md' not in output_rule:
    errors.append('common/rules/prd-output-format.local.md must only target draft version files')
for phrase in ['## 0.6 功能点蓝图', '## 11. 迭代状态', 'deliver 使用 ' + chr(96) + 'common/templates/prd-deliver-template.md' + chr(96)]:
    if phrase not in output_rule:
        errors.append(f'common/rules/prd-output-format.local.md missing current draft-format phrase: {phrase}')

if 'pattern: docs/prd/.*/draft/v[0-9]+\\.md' not in source_rule:
    errors.append('common/rules/source-annotation.local.md must only target draft version files')
if 'deliver/final.md 按交付版要求去掉来源标注' not in source_rule:
    errors.append('common/rules/source-annotation.local.md must explicitly exempt deliver source annotations')

completeness = (root / 'common/skills/sep-completeness-checker/SKILL.md').read_text(encoding='utf-8')
for phrase in [
    'deliver/final.md 读 ' + chr(96) + 'common/templates/prd-deliver-template.md' + chr(96),
    'deliver/final.md 按交付版要求去掉 §8 和所有来源标注',
    '缺关键环节（结果反馈/异常态/确认后结果）按上方规则阻塞退回',
]:
    if phrase not in completeness:
        errors.append(f'common/skills/sep-completeness-checker/SKILL.md missing deliver-specific validation phrase: {phrase}')

draft_pipeline = (root / 'common/skills/sep-draft-pipeline/SKILL.md').read_text(encoding='utf-8')
if '⚠️ [代拍决策:产品] 或唯一 ⚠️ [需确认:产品]' not in draft_pipeline:
    errors.append('common/skills/sep-draft-pipeline/SKILL.md goal must accept self-decided defaults')

for rel, text in {
    'common/rules/no-code-in-prd.local.md': (root / 'common/rules/no-code-in-prd.local.md').read_text(encoding='utf-8'),
    'common/rules/prd-output-format.local.md': output_rule,
    'common/rules/source-annotation.local.md': source_rule,
}.items():
    if re.search(r'pattern: .*\(extract\|draft\|deliver\)', text):
        errors.append(f'{rel} still targets extract/draft/deliver together')
    if 'v.*\\.md' in text or '.*\\.md' in text.split('---', 2)[1]:
        errors.append(f'{rel} pattern is too broad and may match reasoning files')

no_code_rule = (root / 'common/rules/no-code-in-prd.local.md').read_text(encoding='utf-8')
if 'docs/prd/.*/(extract|draft)/v[0-9]+\\.md|docs/prd/.*/deliver/final\\.md' not in no_code_rule:
    errors.append('common/rules/no-code-in-prd.local.md must exclude draft reasoning files')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "deliver zero-source and harvest evidence-chain stay aligned" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []

files = {
    'source_standard': root / 'common' / 'knowledge' / 'source-annotation-standard.md',
    'prd_standard': root / 'common' / 'knowledge' / 'prd-standard.md',
    'deliver_pipeline': root / 'common' / 'skills' / 'sep-deliver-pipeline' / 'SKILL.md',
    'harvest_skill': root / 'domains' / 'finance' / 'skills' / 'sep-knowledge-harvest' / 'SKILL.md',
    'harvest_command': root / 'domains' / 'finance' / 'commands' / 'harvest.md',
    'source_annotator': root / 'common' / 'agents' / 'source-annotator.md',
}
texts = {name: path.read_text(encoding='utf-8') for name, path in files.items()}

required = {
    'source_standard': [
        'deliver/final.md 是交付版正文，必须去掉 draft 阶段的来源/置信度标注',
        '/harvest 通过同一 PRD 工作区的 draft/design/extract/review 过程证据恢复来源链',
        '只有 final.md 而没有过程证据时，只能列候选，不得写库',
        '[source:]',
        '[出处:]',
        '[依据:]',
        '[参考:]',
    ],
    'prd_standard': [
        'draft 有溯源；deliver 零溯源',
        'deliver/final.md 必须移除所有来源/置信度/推测标记',
    ],
    'deliver_pipeline': [
        '每条规则的 [from:xxx]、置信度标注',
        '交付版零技术术语、零来源标注',
    ],
    'harvest_skill': [
        '以 deliver/final.md 判定最终口径，以 draft/design/extract/prototype/review 证据补来源和置信度',
        'final.md 只提供最终业务口径，不要求、也不允许依赖其内联 ' + chr(96) + '[from:]' + chr(96) + ' 标注',
        '若只有 ' + chr(96) + 'final.md' + chr(96) + '、没有任何过程证据包',
        '不得要求 final.md 保留 ' + chr(96) + '[from:]' + chr(96) + ' 来支撑回采',
    ],
    'harvest_command': [
        '终版 PRD + 同工作区过程证据包',
        '交付版 final.md 本身应零溯源标注',
        '若只有 final.md 且没有过程证据包',
        '不可违反原则 → ' + chr(96) + 'domains/finance/knowledge/constitution.md' + chr(96),
        '决策记录/产品边界 → ' + chr(96) + 'domains/finance/knowledge/product-scope.md' + chr(96),
    ],
    'source_annotator': [
        'For draft ' + chr(96) + 'v*.md' + chr(96) + ', ensure every business rule',
        'For deliver ' + chr(96) + 'final.md' + chr(96) + ', ensure all draft-stage source/confidence markers have been removed',
        '[source:]',
        '[出处:]',
        '[依据:]',
        '[参考:]',
        'product-pending markers',
    ],
}
for name, phrases in required.items():
    for phrase in phrases:
        if phrase not in texts[name]:
            errors.append(f'{files[name].relative_to(root)} missing phase-boundary phrase: {phrase}')

stale = {
    'harvest_skill': [
        '业务规则（有 [from:xxx] 标注）',
        '每条待写入的知识条目有来源标注（[来源:xxx]）和置信度标记',
        '读取完整 PRD 内容',
    ],
    'harvest_command': [
        '从已确认的终版 PRD 中提取知识',
        '读取指定路径的 PRD 文件',
        '全局原则/决策 → ' + chr(96) + 'domains/finance/knowledge/system-overview.md' + chr(96),
    ],
}
for name, patterns in stale.items():
    for pattern in patterns:
        if pattern in texts[name]:
            errors.append(f'{files[name].relative_to(root)} contains stale harvest/source-boundary wording: {pattern}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "prototype HTML evidence is mandatory across deliver wiring" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
required = {
    'common/templates/prd-deliver-template.md': [
        '必须有同名 html 存证',
        '过不了 hook Check9',
    ],
    'domains/finance/skills/sep-prototype-generate/SKILL.md': [
        'deliver hard-hook Check9 的落盘条件',
        '只导出 png 不留同名 html = final.md 落盘被拦',
    ],
    'common/skills/sep-deliver-pipeline/SKILL.md': [
        '有 png 但缺同名 html 存证',
        '每张 PNG 有同名 html 存证',
    ],
    'node-contracts/scenario/prototype.yaml': [
        '每张 png 必须保存同名 html',
        'hard-hook Check9 的落盘条件',
    ],
    'node-contracts/scenario/deliver.yaml': [
        '每张 PNG 有同路径同名 .html 存证',
        '缺 html 存证',
    ],
    'common/skills/sep-completeness-checker/SKILL.md': [
        '同名 html 存证核对（可数，阻塞）',
        '缺 html 存证',
    ],
    'AGENTS.md': [
        '每张 PNG 有同路径同名 HTML 存证',
        '[source:]/[来源:]/[出处:]/[依据:]/[参考:]/[ref:]',
    ],
    'CLAUDE.md': [
        '每张 PNG 有同路径同名 HTML 存证',
        '[source:]/[来源:]/[出处:]/[依据:]/[参考:]/[ref:]',
    ],
}
for rel, phrases in required.items():
    text = (root / rel).read_text(encoding='utf-8')
    for phrase in phrases:
        if phrase not in text:
            errors.append(f'{rel} missing mandatory prototype html evidence phrase: {phrase}')

stale_patterns = {
    'common/templates/prd-deliver-template.md': ['应有同名 html 存证'],
    'domains/finance/skills/sep-prototype-generate/SKILL.md': [
        '只导出 png 不留同名 html = 无法自证真实、复核时判存疑',
    ],
}
for rel, patterns in stale_patterns.items():
    text = (root / rel).read_text(encoding='utf-8')
    for pattern in patterns:
        if pattern in text:
            errors.append(f'{rel} contains stale weak html-evidence wording: {pattern}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "deliver marker aliases stay aligned across hook and metrics" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
aliases = ['from', 'source', '来源', '出处', '依据', '参考', 'ref']
hook = (root / 'common/hooks/validate-prd-write.sh').read_text(encoding='utf-8')
metric = (root / 'common/skills/sep-prd-metrics/scripts/metrics/deliver_validation.py').read_text(encoding='utf-8')
source_standard = (root / 'common/knowledge/source-annotation-standard.md').read_text(encoding='utf-8')
source_annotator = (root / 'common/agents/source-annotator.md').read_text(encoding='utf-8')
for alias in aliases:
    for rel, text in [
        ('common/hooks/validate-prd-write.sh', hook),
        ('common/skills/sep-prd-metrics/scripts/metrics/deliver_validation.py', metric),
        ('common/knowledge/source-annotation-standard.md', source_standard),
        ('common/agents/source-annotator.md', source_annotator),
    ]:
        token = f'[{alias}:' if alias.isascii() else f'[{alias}:'
        if alias not in text and token not in text:
            errors.append(f'{rel} missing deliver source-marker alias: {alias}')
for phrase in ['推断', '推测', '代拍决策', '不对就改', '待确认:产品', '需确认:产品']:
    for rel, text in [
        ('common/hooks/validate-prd-write.sh', hook),
        ('common/skills/sep-prd-metrics/scripts/metrics/deliver_validation.py', metric),
        ('common/agents/source-annotator.md', source_annotator),
    ]:
        if phrase not in text:
            errors.append(f'{rel} missing deliver residue marker: {phrase}')
if '含全角【】写法' not in hook or 'fullwidth' not in source_annotator:
    errors.append('deliver marker docs must mention fullwidth bracket forms')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "SessionStart hook advertises current commands" "python3 - <<'PY'
from pathlib import Path
import json
import sys

root = Path('$ROOT')
errors = []
hooks = json.loads((root / 'common/hooks/hooks.json').read_text(encoding='utf-8'))
session = hooks.get('hooks', {}).get('SessionStart', [])
prompt = '\n'.join(
    hook.get('prompt', '')
    for entry in session
    for hook in entry.get('hooks', [])
    if hook.get('type') == 'prompt'
)

for command in ['/ask', '/extract', '/design', '/draft', '/prototype', '/deliver', '/sync-core', '/distill', '/learn', '/intake', '/ground-check', '/harvest']:
    if command not in prompt:
        errors.append(f'common/hooks/hooks.json SessionStart prompt missing command {command}')

if '代码/架构过期走 /sync-core，产品认知过期走 /distill' not in prompt:
    errors.append('common/hooks/hooks.json SessionStart freshness guidance does not distinguish /sync-core and /distill')
for required in ['「状态」列', 'TTL到期/过期/stale/expired', '禁止输出\'✅ 知识库全部在保鲜期内\'']:
    if required not in prompt:
        errors.append(f'common/hooks/hooks.json SessionStart prompt must surface kb-status status-column freshness markers: missing {required}')

gate_principles = (root / '_meta' / 'gate-design-principles.md').read_text(encoding='utf-8')
if 'png 磁盘存在' in gate_principles:
    errors.append('_meta/gate-design-principles.md still describes old png existence-only gate')
if '当前 PRD 的 png 有效文件' not in gate_principles or '假路径/假扩展名/跨 PRD 借图' not in gate_principles:
    errors.append('_meta/gate-design-principles.md must describe current-PRD valid-PNG gate and fake path/extension/cross-PRD guard')

scope_filter_log = (root / '_meta' / 'scope-filter-log.md').read_text(encoding='utf-8')
if '过滤掉的越界追问记录' in scope_filter_log or '| 日期 | 被过滤追问 |' in scope_filter_log:
    errors.append('_meta/scope-filter-log.md must not imply every logged candidate was filtered')
if '过滤/保留都可记录' not in scope_filter_log or '| 日期 | 追问候选 | 命中规则 | 判定 | BRD来源 |' not in scope_filter_log:
    errors.append('_meta/scope-filter-log.md must describe scope-filter decisions, not only filtered questions')

stop_prompt = '\n'.join(
    hook.get('prompt', '')
    for entry in hooks.get('hooks', {}).get('Stop', [])
    for hook in entry.get('hooks', [])
)
if '经用户确认后才写入' not in stop_prompt:
    errors.append('common/hooks/hooks.json Stop prompt must require confirmation before recording gaps')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "/ask gap recording requires confirmation" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
errors = []
ask_command = (root / 'domains/finance/commands/ask.md').read_text(encoding='utf-8')
ask_contract = yaml.safe_load((root / 'node-contracts/program/ask.yaml').read_text(encoding='utf-8')) or {}
frontmatter = ask_command.split('---', 2)[1]

tick = chr(96)
for phrase in ['提议记录到 ' + tick + '_meta/gaps.md' + tick, '确认后才写入']:
    if phrase not in ask_command:
        errors.append(f'domains/finance/commands/ask.md missing confirmation phrase: {phrase}')

if ask_contract.get('manualConfirmation') != 'partial':
    errors.append('node-contracts/program/ask.yaml manualConfirmation must be partial')

if '"Agent"' in frontmatter:
    errors.append('domains/finance/commands/ask.md should not allow Agent for read-mostly Q&A')

contract_text = (root / 'node-contracts/program/ask.yaml').read_text(encoding='utf-8')
if '禁止静默改知识库' not in contract_text:
    errors.append('node-contracts/program/ask.yaml missing no-silent-write gate')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "knowledge writes never bypass confirmation" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
stale_patterns = [
    '自动更新，不走 PM 确认',
    '纯代码事实自动写',
    '纯代码事实自动；',
    '不走 PM 确认',
    '自动写入不走',
    '自动写入，不走',
    'PM 确认后（或纯代码事实自动）',
]
scan_roots = [
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / 'common',
    root / 'domains',
    root / 'node-contracts',
    root / 'pipeline-templates',
]
for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*'))
    for path in paths:
        if not path.is_file() or path.suffix not in {'.md', '.yaml', '.yml', '.json'}:
            continue
        if path.name in {'metrics.json', 'report.html'}:
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for pattern in stale_patterns:
            if pattern in text:
                errors.append(f'{path.relative_to(root)} contains stale write-confirmation pattern: {pattern}')

required_phrases = [
    ('domains/finance/commands/distill.md', '经 PM 确认后填充知识库模板'),
    ('domains/finance/commands/learn.md', '经 PM 确认后写入知识库'),
    ('domains/finance/commands/sync-core.md', '确认后同步到 code-context'),
    ('domains/finance/commands/sync-core.md', '写入前必须获得本次同步确认'),
    ('node-contracts/program/sync-core.yaml', '禁止静默写知识库'),
    ('domains/finance/skills/sep-knowledge-distill/SKILL.md', '写入前仍必须展示 diff 摘要并获得本次同步确认'),
    ('domains/finance/commands/harvest.md', '证据过期:需复核'),
    ('domains/finance/skills/sep-knowledge-harvest/SKILL.md', '证据过期:需复核'),
    ('node-contracts/program/harvest.yaml', '证据新鲜度'),
]
for rel, phrase in required_phrases:
    if phrase not in (root / rel).read_text(encoding='utf-8', errors='ignore'):
        errors.append(f'{rel} missing write-confirmation phrase: {phrase}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "code-source sync always uses jd-repos release baseline" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
tick = chr(96)
required = {
    'AGENTS.md': [
        'origin/release',
        'git -C ~/jd-repos/<repo> show origin/release:<path>',
        '旧的 ' + tick + '.repos/<repo>' + tick + ' 副本已冻结陈旧',
    ],
    'CLAUDE.md': [
        'origin/release',
        'git -C ~/jd-repos/<repo> show origin/release:<path>',
        '旧的 ' + tick + '.repos/<repo>' + tick + ' 副本已冻结陈旧',
    ],
    'domains/finance/commands/sync-core.md': [
        '禁止使用冻结的 ' + tick + '.repos/<repo>' + tick + ' 副本',
        'git show origin/release:<path>',
        tick + '~/jd-repos/<repo>' + tick + ' 执行',
    ],
    'node-contracts/program/sync-core.yaml': [
        '禁止使用冻结 .repos/<repo> 副本',
        'git -C ~/jd-repos/<repo> show origin/release:<path>',
    ],
    'domains/finance/skills/sep-knowledge-distill/SKILL.md': [
        '不要用冻结 ' + tick + '.repos' + tick,
        'git -C ~/jd-repos/<repo> show origin/release:<path>',
    ],
    'domains/finance/knowledge/architecture/code-context/index.md': [
        '不要用 ' + tick + '.repos/<name>' + tick,
        'origin/release',
        '~/jd-repos',
    ],
}
for rel, phrases in required.items():
    text = (root / rel).read_text(encoding='utf-8', errors='ignore')
    for phrase in phrases:
        if phrase not in text:
            errors.append(f'{rel} missing jd-repos release-baseline phrase: {phrase}')

for rel in [
    'domains/finance/commands/sync-core.md',
    'node-contracts/program/sync-core.yaml',
    'domains/finance/skills/sep-knowledge-distill/SKILL.md',
    'AGENTS.md',
    'CLAUDE.md',
]:
    text = (root / rel).read_text(encoding='utf-8', errors='ignore')
    if 'master vs origin/release' not in text and 'master..origin/release' not in text:
        errors.append(f'{rel} must require master/origin release diff, not master-only reads')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "knowledge operation routing uses authoritative targets" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
rule_learning = (root / 'domains' / 'finance' / 'skills' / 'sep-rule-learning' / 'SKILL.md').read_text(encoding='utf-8')
ground_check = (root / 'domains' / 'finance' / 'skills' / 'sep-ground-check' / 'SKILL.md').read_text(encoding='utf-8')
ground_command = (root / 'domains' / 'finance' / 'commands' / 'ground-check.md').read_text(encoding='utf-8')
ground_contract = (root / 'node-contracts' / 'program' / 'ground-check.yaml').read_text(encoding='utf-8')
knowledge_loader = (root / 'common' / 'skills' / 'sep-knowledge-loader' / 'SKILL.md').read_text(encoding='utf-8')
knowledge_loader_template = (root / 'common' / 'skills' / 'sep-knowledge-loader' / 'template.md').read_text(encoding='utf-8')

for phrase in [
    'domains/finance/knowledge/constitution.md（权威落点）',
    'domains/finance/knowledge/glossary.md（权威落点）',
    'system-overview.md' + chr(96) + ' 是代码事实层',
    '不能退回“两系统”模型',
]:
    if phrase not in rule_learning:
        errors.append(f'domains/finance/skills/sep-rule-learning/SKILL.md missing authoritative-routing phrase: {phrase}')

for stale in [
    'domains/finance/knowledge/system-overview.md "不可违反原则" + domains/finance/knowledge/constitution.md',
    'domains/finance/knowledge/system-overview.md "核心概念" + domains/finance/knowledge/glossary.md',
    '架构决策必须标注影响系统（jd-sep / fin-point-mall / 两者）',
]:
    if stale in rule_learning:
        errors.append(f'domains/finance/skills/sep-rule-learning/SKILL.md contains stale routing phrase: {stale}')

for phrase in [
    '只在报告中给处置建议，不静默写入/不强制当场追问',
    'kb-status' + chr(96) + ' 的「状态」列优先于日期计算',
    '禁止输出“全部在保鲜期”假绿',
    '代码事实/架构事实过期 → 建议 /sync-core',
    '产品决策/业务规则过期 → 建议 PM 确认',
    'system-overview.md' + chr(96) + ' 的「代码级硬约束/代码依据」列',
]:
    if phrase not in ground_check:
        errors.append(f'domains/finance/skills/sep-ground-check/SKILL.md missing health-check routing phrase: {phrase}')

if 'expired 项 → 询问 PM' in ground_check:
    errors.append('domains/finance/skills/sep-ground-check/SKILL.md still forces PM question for expired knowledge')

for rel, text in [
    ('domains/finance/commands/ground-check.md', ground_command),
    ('node-contracts/program/ground-check.yaml', ground_contract),
]:
    if '过期项询问 PM' in text or '过期项才询问 PM' in text:
        errors.append(f'{rel} still forces PM question for expired knowledge')
    if '只' not in text or '处置建议' not in text or '/sync-core' not in text:
        errors.append(f'{rel} must route expired knowledge to report-only remediation suggestions')

for phrase in [
    '_meta/kb-status.md',
    '_meta/freshness.yaml',
    '「状态」列优先于日期计算',
    '新鲜度告警',
    '禁止只在“已加载知识”打勾',
    '~/jd-repos/<repo>',
    'origin/release',
    '[⚠️ 过期知识冲突]',
]:
    if phrase not in knowledge_loader:
        errors.append(f'common/skills/sep-knowledge-loader/SKILL.md missing freshness-load phrase: {phrase}')
for phrase in ['## 新鲜度告警（必须输出）', '~/jd-repos/<repo>', 'origin/release', '仅作待复核线索']:
    if phrase not in knowledge_loader_template:
        errors.append(f'common/skills/sep-knowledge-loader/template.md missing freshness-output phrase: {phrase}')

freshness_consumers = {
    'common/commands/extract.md': ['新鲜度告警', 'origin/release', '/sync-core', '已确认事实'],
    'common/commands/draft.md': ['新鲜度告警', 'sep-draft-pipeline / Writer / Reviewer', 'origin/release', '现状/已支持/已确认'],
    'domains/finance/commands/design.md': ['新鲜度告警', 'codegraph', 'origin/release', '标盲区'],
    'domains/finance/commands/prototype.md': ['新鲜度告警', 'frontend-context', '真实渲染', '⚠️[待补真锚]'],
    'common/skills/sep-extract-pipeline/SKILL.md': ['新鲜度告警', 'origin/release', '待复核线索', 'gap 三档'],
    'domains/finance/skills/sep-extract-reviewer/SKILL.md': ['新鲜度告警', 'origin/release', '待复核线索', '依据过期'],
    'common/skills/sep-draft-pipeline/SKILL.md': ['新鲜度告警', 'Writer/Reviewer', 'origin/release', 'D1/D6 finding'],
    'common/skills/sep-prd-writer/SKILL.md': ['新鲜度优先', '新鲜度告警', 'origin/release', '[⚠️ 过期知识待复核]'],
    'domains/finance/skills/sep-architecture-mapper/SKILL.md': ['新鲜度告警', 'origin/release', '待复核线索', '已确认'],
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': ['新鲜度声明闸', 'origin/release', '过期知识被当确认事实', 'D6.5: 新鲜度处理合规'],
    'domains/finance/skills/sep-prototype-generate/SKILL.md': ['新鲜度告警', 'capability-graph', 'frontend-context', '待补真锚'],
    'domains/finance/skills/sep-solution-design/SKILL.md': ['新鲜度告警', 'code-context', 'origin/release', '待复核线索'],
    'node-contracts/scenario/extract.yaml': ['新鲜度消费', '新鲜度告警', 'origin/release', 'gap 证据'],
    'node-contracts/scenario/draft.yaml': ['sep-knowledge-loader', '新鲜度消费', 'Writer/Reviewer', 'origin/release'],
    'node-contracts/scenario/design.yaml': ['新鲜度消费', 'code-context/architecture/gap', 'origin/release'],
    'node-contracts/scenario/prototype.yaml': ['新鲜度消费', 'capability-graph/frontend-context/design-tokens', '待补真锚'],
}
for rel, phrases in freshness_consumers.items():
    text = (root / rel).read_text(encoding='utf-8', errors='ignore')
    for phrase in phrases:
        if phrase not in text:
            errors.append(f'{rel} missing freshness-consumption phrase: {phrase}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Capability graph validator ---"
check "capability graph hard-error validator passes" "python3 $ROOT/domains/finance/knowledge/architecture/scripts/validate-capability-graph.py"

echo ""
echo "--- Command-to-skill names ---"
check "commands use current sep-* skill names" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []
skill_dirs = {
    path.parent.name
    for base in [root / 'common' / 'skills', root / 'domains' / 'finance' / 'skills']
    for path in base.glob('*/SKILL.md')
}

required_mentions = {
    'common/commands/extract.md': ['sep-knowledge-loader', 'sep-architecture-mapper', 'sep-extract-pipeline', 'sep-extract-reviewer'],
    'common/commands/draft.md': ['sep-knowledge-loader', 'sep-draft-pipeline'],
    'common/commands/deliver.md': ['sep-deliver-pipeline', 'sep-language-compliance', 'sep-completeness-checker'],
    'domains/finance/commands/intake.md': ['sep-chat-intake', 'sep-chat-parser'],
    'domains/finance/commands/prototype.md': ['sep-knowledge-loader', 'sep-prototype-generate'],
    'domains/finance/commands/harvest.md': ['sep-knowledge-harvest'],
    'domains/finance/commands/design.md': ['sep-knowledge-loader', 'sep-solution-design'],
    'domains/finance/commands/distill.md': ['sep-knowledge-distill', 'sep-distill-extractor'],
    'domains/finance/commands/sync-core.md': ['sep-distill-extractor'],
    'domains/finance/commands/ground-check.md': ['sep-ground-check'],
}

for relpath, names in required_mentions.items():
    text = (root / relpath).read_text(encoding='utf-8')
    for name in names:
        if name not in skill_dirs:
            errors.append(f'test config references missing skill: {name}')
        if name not in text:
            errors.append(f'{relpath}: missing skill mention {name}')

knowledge_loader = (root / 'common' / 'skills' / 'sep-knowledge-loader' / 'SKILL.md').read_text(encoding='utf-8')
for command in ['/ask', '/extract', '/design', '/draft', '/prototype']:
    if command not in knowledge_loader:
        errors.append(f'common/skills/sep-knowledge-loader/SKILL.md missing command coverage {command}')

draft_command = (root / 'common' / 'commands' / 'draft.md').read_text(encoding='utf-8')
for phrase in ['7层知识接地', 'Writer-Reviewer loop', 'Reviewer >= L1', '⚠️ [代拍决策:产品]']:
    if phrase not in draft_command:
        errors.append(f'common/commands/draft.md missing current draft flow phrase: {phrase}')
for stale in ['6层知识接地', '5维并行验证', '5维全通过']:
    if stale in draft_command:
        errors.append(f'common/commands/draft.md contains stale draft flow phrase: {stale}')

deliver_command = (root / 'common' / 'commands' / 'deliver.md').read_text(encoding='utf-8')
deliver_pipeline = (root / 'common/skills/sep-deliver-pipeline/SKILL.md').read_text(encoding='utf-8')
deliver_contract_text = (root / 'node-contracts/scenario/deliver.yaml').read_text(encoding='utf-8')
pipeline_template = (root / 'pipeline-templates/points-prd-flow-v1.yaml').read_text(encoding='utf-8')
language_compliance = (root / 'common/skills/sep-language-compliance/SKILL.md').read_text(encoding='utf-8')
validator_text = (root / 'common/hooks/validate-prd-write.sh').read_text(encoding='utf-8')
for phrase in ['§3A 交互投影与真实渲染截图校验', 'final.md + final.docx', 'docs/prototypes/{prd_id}/*.png', '本需求无页面变更']:
    if phrase not in deliver_command:
        errors.append(f'common/commands/deliver.md missing current deliver flow phrase: {phrase}')
for phrase in ['过期知识待复核', 'TTL到期', '待复核线索', '需 ' + chr(96) + '/sync-core' + chr(96)]:
    if phrase not in deliver_command:
        errors.append(f'common/commands/deliver.md missing deliver stale-knowledge blocker phrase: {phrase}')
for phrase in [chr(96) + 'final.docx' + chr(96) + ' 不存在', '本次 deliver 未完成', '不能只交 ' + chr(96) + 'final.md' + chr(96)]:
    if phrase not in deliver_command:
        errors.append(f'common/commands/deliver.md missing Word export blocker phrase: {phrase}')
for phrase in ['失败即回退', 'final.docx 不存在', '不能只交 final.md']:
    if phrase not in deliver_pipeline:
        errors.append(f'common/skills/sep-deliver-pipeline/SKILL.md missing Word export hardening phrase: {phrase}')
if '--resource-path=.:../../..:../../../prototypes/{prd_id}' not in deliver_pipeline:
    errors.append('common/skills/sep-deliver-pipeline/SKILL.md pandoc resource-path must support docs/prototypes/... and ../../../prototypes/... image refs')
for phrase in ['Word 双版失败即未完成', 'docx media 为 0', 'media 数少于 §3A 唯一原型图数', '不能只交 final.md']:
    if phrase not in deliver_contract_text:
        errors.append(f'node-contracts/scenario/deliver.yaml missing Word export hardening phrase: {phrase}')
for phrase in ['拦截 deliver 残留来源/置信度标注', '只挡无图/假路径/坏 png/跨 PRD 借图', '含 ../ 路径逃逸', '不判断 png 是否真实渲染']:
    if phrase not in deliver_contract_text:
        errors.append(f'node-contracts/scenario/deliver.yaml missing deliver hook boundary phrase: {phrase}')
for phrase in ['推断/推测标签', '不确定性标签残留', '过期知识/待复核标签', '过期知识拖尾']:
    if phrase not in deliver_contract_text:
        errors.append(f'node-contracts/scenario/deliver.yaml missing deliver uncertainty marker blocker phrase: {phrase}')
for phrase in ['交付版不得残留推断/推测标签', '真未定项移入待确认事项']:
    if phrase not in deliver_pipeline:
        errors.append(f'common/skills/sep-deliver-pipeline/SKILL.md missing deliver inference cleanup phrase: {phrase}')
for phrase in ['代拍/口语化决策标记', '草稿措辞残留']:
    if phrase not in deliver_contract_text:
        errors.append(f'node-contracts/scenario/deliver.yaml missing deliver draft-decision marker blocker phrase: {phrase}')
for phrase in ['交付版不得残留代拍/口语化决策标记', '已自决项改写成确定业务规则']:
    if phrase not in deliver_pipeline:
        errors.append(f'common/skills/sep-deliver-pipeline/SKILL.md missing deliver draft-decision cleanup phrase: {phrase}')
for phrase in ['产品待确认项', '产品问题拖尾']:
    if phrase not in deliver_contract_text:
        errors.append(f'node-contracts/scenario/deliver.yaml missing deliver product-pending blocker phrase: {phrase}')
for phrase in ['交付版不得残留产品待确认项', 'deliver §6 只保留业务/研发/待产研/架构类确认事项']:
    if phrase not in deliver_pipeline:
        errors.append(f'common/skills/sep-deliver-pipeline/SKILL.md missing deliver product-pending cleanup phrase: {phrase}')
for phrase in ['当前 PRD 目录下的有效 PNG', '跨 PRD 借图']:
    if phrase not in pipeline_template:
        errors.append(f'pipeline-templates/points-prd-flow-v1.yaml missing current-PRD png gate phrase: {phrase}')

prototype_command = (root / 'domains/finance/commands/prototype.md').read_text(encoding='utf-8')
prototype_contract = (root / 'node-contracts/scenario/prototype.yaml').read_text(encoding='utf-8')
prototype_skill = (root / 'domains/finance/skills/sep-prototype-generate/SKILL.md').read_text(encoding='utf-8')
for phrase in ['A 真实渲染截图', '替代真实渲染', '当前 PRD 有效 PNG', '只产 HTML 不够', '7 必需帧']:
    if phrase not in prototype_command:
        errors.append(f'domains/finance/commands/prototype.md missing true-render flow phrase: {phrase}')
for rel, text in {
    'node-contracts/scenario/prototype.yaml': prototype_contract,
    'domains/finance/skills/sep-prototype-generate/SKILL.md': prototype_skill,
    'common/skills/sep-completeness-checker/SKILL.md': (root / 'common/skills/sep-completeness-checker/SKILL.md').read_text(encoding='utf-8'),
}.items():
    for phrase in ['同名 html', 'frame-01.png', 'frame-01.html']:
        if phrase not in text:
            errors.append(f'{rel} missing prototype sidecar evidence phrase: {phrase}')

for phrase in ['实现机制词（如 Saga、事务编排、状态机、缓存分片、BFF）', '改写成业务后果/处理规则', '失败后自动恢复已完成步骤']:
    if phrase not in language_compliance:
        errors.append(f'common/skills/sep-language-compliance/SKILL.md missing technical-term business rewrite phrase: {phrase}')
if '事务/Saga | — | 保留原样' in language_compliance:
    errors.append('common/skills/sep-language-compliance/SKILL.md still whitelists Saga/事务 as-is')
for phrase in ['DTO', 'VO', 'BO', 'PO', 'Facade', 'Manager', 'Provider', 'Client', 'Task', 'Job', 'JSF', 'JMQ', 'SOA', 'Redis', 'Tair', 'MySQL', 'ElasticSearch', 'task/job/batch/schedule']:
    if phrase not in validator_text and phrase != 'task/job/batch/schedule':
        errors.append(f'common/hooks/validate-prd-write.sh missing expected technical-term guard: {phrase}')
    if phrase not in language_compliance:
        errors.append(f'common/skills/sep-language-compliance/SKILL.md missing validator-aligned technical term: {phrase}')

architecture_mapper = (root / 'domains/finance/skills/sep-architecture-mapper/SKILL.md').read_text(encoding='utf-8')
for phrase in ['先查全 ' + chr(96) + 'capability-map' + chr(96), '能按现有链路、迁移状态、兑换单归属自决', '不得直接把技术模糊上抛成 ' + chr(96) + '[产品]' + chr(96)]:
    if phrase not in architecture_mapper:
        errors.append(f'domains/finance/skills/sep-architecture-mapper/SKILL.md missing architecture self-decision phrase: {phrase}')
if '模糊处标 ' + chr(96) + '⚠️ [需研发确认]' + chr(96) + '，不猜' in architecture_mapper:
    errors.append('domains/finance/skills/sep-architecture-mapper/SKILL.md still routes all ambiguity to研发确认')

ask_command = (root / 'domains' / 'finance' / 'commands' / 'ask.md').read_text(encoding='utf-8')
ask_contract = (root / 'node-contracts' / 'program' / 'ask.yaml').read_text(encoding='utf-8')
if '"Bash"' not in ask_command or 'codegraph query/callees/impact' not in ask_command:
    errors.append('domains/finance/commands/ask.md must allow and document codegraph CLI deep analysis')
for phrase in ['~/jd-repos/<repo>', 'release 双基线', '原始类名/file:line 只作证据']:
    if phrase not in ask_command and phrase not in ask_contract:
        errors.append(f'/ask wiring missing codegraph evidence guard phrase: {phrase}')
for phrase in ['新鲜度告警', '过期知识待复核', 'origin/release', '/sync-core']:
    if phrase not in ask_command and phrase not in ask_contract:
        errors.append(f'/ask wiring missing freshness-consumption phrase: {phrase}')

extract_command = (root / 'common' / 'commands' / 'extract.md').read_text(encoding='utf-8')
for phrase in ['需求判定案例库', '失效模式库', '类型骨架', '因子索引', 'gap 判定']:
    if phrase not in extract_command:
        errors.append(f'common/commands/extract.md missing complete loader phrase: {phrase}')
tick = chr(96)
for phrase in ['全流程 ' + tick + '[产品]' + tick + ' 只保留 1 个最关键问题', '产品阻塞清零']:
    if phrase not in extract_command:
        errors.append(f'common/commands/extract.md missing product-blocker phrase: {phrase}')

question_router = (root / 'common' / 'skills' / 'sep-question-router' / 'SKILL.md').read_text(encoding='utf-8')
if '范围/优先级/用户流/边界/异常' in question_router:
    errors.append('common/skills/sep-question-router/SKILL.md must not route UX/boundary/exception directly to [产品] before self-decision')
if '无法从代码/知识库/体验原则自决' not in question_router:
    errors.append('common/skills/sep-question-router/SKILL.md missing tightened [产品] criterion')

loader_template = (root / 'common' / 'skills' / 'sep-knowledge-loader' / 'template.md').read_text(encoding='utf-8')
required_loader_content_slots = [
    'learned-rules.md',
    'product-scope.md',
    'constitution.md',
    'business-rules.md',
    'requirement-judgment-cases.md',
    'requirement-analysis-spines.md',
    'requirement-type-spines.md',
    'factor-index.md',
    'thinking-factors.md',
    'thinking-factors-generic.md',
    'gap-judgment.md',
    'requirements-dimensions.md',
    'requirements-dimensions-domain.md',
    'cross-module-rules.md',
    'prd-standard.md',
    'source-annotation-standard.md',
    'business-language-guide.md',
    'thinking-model-checklist.md',
    'thinking-model-grading.md',
    'writer-step-checklist.md',
]
for filename in required_loader_content_slots:
    if filename not in knowledge_loader:
        errors.append(f'common/skills/sep-knowledge-loader/SKILL.md missing required load rule for {filename}')
    if filename not in loader_template:
        errors.append(f'common/skills/sep-knowledge-loader/template.md missing content slot for {filename}')
if '禁止只在“已加载知识”打勾不粘贴正文' not in knowledge_loader:
    errors.append('common/skills/sep-knowledge-loader/SKILL.md must forbid checklist-only loading without content')

gap_judgment = (root / 'domains' / 'finance' / 'knowledge' / 'gap-judgment.md').read_text(encoding='utf-8')
extract_pipeline = (root / 'common' / 'skills' / 'sep-extract-pipeline' / 'SKILL.md').read_text(encoding='utf-8')
extract_reviewer = (root / 'domains' / 'finance' / 'skills' / 'sep-extract-reviewer' / 'SKILL.md').read_text(encoding='utf-8')
extract_contract = (root / 'node-contracts' / 'scenario' / 'extract.yaml').read_text(encoding='utf-8')
prototype_skill = (root / 'domains/finance/skills/sep-prototype-generate/SKILL.md').read_text(encoding='utf-8')
for rel, text in {
    'domains/finance/knowledge/gap-judgment.md': gap_judgment,
    'common/skills/sep-extract-pipeline/SKILL.md': extract_pipeline,
    'domains/finance/skills/sep-extract-reviewer/SKILL.md': extract_reviewer,
    'node-contracts/scenario/extract.yaml': extract_contract,
}.items():
    if 'gap-evidence-v' not in text or 'GE' not in text:
        errors.append(f'{rel} missing GE gap evidence protocol')
if '具体能力名+file:line' in extract_pipeline or '具体能力名+file:line' in extract_contract:
    errors.append('extract pipeline/contract must not require file:line inside extract正文')
if '清单必须附具体能力名 + file:line' in extract_reviewer:
    errors.append('extract-reviewer must read GE evidence instead of requiring file:line in清单')
for phrase in ['低置信自判 + 采用依据', '不得把类型判定不准直接上抛']:
    if phrase not in extract_pipeline:
        errors.append(f'common/skills/sep-extract-pipeline/SKILL.md missing type self-decision guard: {phrase}')
if '前 8 条失效模式' in extract_pipeline:
    errors.append('common/skills/sep-extract-pipeline/SKILL.md still limits Step 2.4 to first 8 failure modes')
for rel, text in {
    'common/skills/sep-extract-pipeline/SKILL.md': extract_pipeline,
    'node-contracts/scenario/extract.yaml': extract_contract,
}.items():
    for phrase in ['全量失效模式', '入口形态错配', '集合化语义坍塌', '批次/集合键', '幂等/重跑', '特殊路径自查']:
        if phrase not in text:
            errors.append(f'{rel} missing extract failure-mode coverage phrase: {phrase}')
if '产品阻塞清零' not in extract_contract:
    errors.append('node-contracts/scenario/extract.yaml missing product-blocker completion wording')
tick = chr(96)
for phrase in [tick + '[业务]' + tick + '/' + tick + '[研发]' + tick + '/' + tick + '🔧' + tick + '/' + tick + '🏗️' + tick + ' 非阻塞', '不要求清零']:
    if phrase not in extract_pipeline:
        errors.append(f'common/skills/sep-extract-pipeline/SKILL.md missing non-product carry-forward guard: {phrase}')
for phrase in ['默认不纳入本期原型/PRD 主流程', '全流程唯一 ' + chr(96) + '[产品]' + chr(96) + ' 问题名额尚未使用', '不得逐个上抛']:
    if phrase not in prototype_skill:
        errors.append(f'domains/finance/skills/sep-prototype-generate/SKILL.md missing suspicious-control self-decision guard: {phrase}')

prd_standard = (root / 'common' / 'knowledge' / 'prd-standard.md').read_text(encoding='utf-8')
prd_reviewer = (root / 'domains' / 'finance' / 'skills' / 'sep-prd-reviewer' / 'SKILL.md').read_text(encoding='utf-8')
prd_writer = (root / 'common' / 'skills' / 'sep-prd-writer' / 'SKILL.md').read_text(encoding='utf-8')
draft_command = (root / 'common' / 'commands' / 'draft.md').read_text(encoding='utf-8')
draft_template = (root / 'common/templates/prd-draft-template.md').read_text(encoding='utf-8')
design_template = (root / 'common/templates/prd-design-template.md').read_text(encoding='utf-8')
design_contract_text = (root / 'node-contracts/scenario/design.yaml').read_text(encoding='utf-8')
metrics_spec_text = (root / 'common/skills/sep-prd-metrics/references/metrics-spec.md').read_text(encoding='utf-8')
domain_blocks = (root / 'domains/finance/templates/prd-domain-blocks.md').read_text(encoding='utf-8')
hooks_json = (root / 'common/hooks/hooks.json').read_text(encoding='utf-8')
for rel, text in {
    'common/knowledge/prd-standard.md': prd_standard,
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': prd_reviewer,
}.items():
    if 'L1-1 ~ L1-5' in text:
        errors.append(f'{rel} must check L1-1 ~ L1-8, not stale L1-1 ~ L1-5')
    if 'L1-1 ~ L1-8' not in text:
        errors.append(f'{rel} missing L1-1 ~ L1-8 judgment flow')
if '追问前先过 5 层查询' in prd_writer or '5 层都无答案' in prd_writer:
    errors.append('common/skills/sep-prd-writer/SKILL.md still uses stale 5-layer query wording')
for phrase in ['多层知识接地', 'product-scope.md', 'requirement-type-spines.md', 'docs/prd/<id>/design/*.md']:
    if phrase not in prd_writer:
        errors.append(f'common/skills/sep-prd-writer/SKILL.md missing current knowledge grounding phrase: {phrase}')
if '禁止只写泛化 ' + chr(96) + '⚠️' + chr(96) + ' 占位' not in prd_writer:
    errors.append('common/skills/sep-prd-writer/SKILL.md must forbid generic warning placeholders without self-decision routing')
writer_checklist_text = (root / 'domains/finance/knowledge/writer-step-checklist.md').read_text(encoding='utf-8')
for rel, text in {
    'common/commands/draft.md': draft_command,
    'common/skills/sep-prd-writer/SKILL.md': prd_writer,
    'domains/finance/knowledge/writer-step-checklist.md': writer_checklist_text,
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': prd_reviewer,
}.items():
    for phrase in ['现状/已确认声明闸', '同一动作', '同一时机', '同一对象', '同一分支方向']:
        if phrase not in text:
            errors.append(f'{rel} missing current-state assertion guard phrase: {phrase}')
for phrase in ['### D9: 字段级规格 + 下游可开工度', 'L1-7 字段级规格雏形', 'L1-8 下游可开工度四问', 'backend-logic-checklists.md', '### D9 字段级规格 + 下游可开工度（阶段1产出）']:
    if phrase not in prd_reviewer:
        errors.append(f'domains/finance/skills/sep-prd-reviewer/SKILL.md missing D9 coverage phrase: {phrase}')
display_partition_sources = {
    'domains/finance/knowledge/requirement-type-spines.md': (root / 'domains/finance/knowledge/requirement-type-spines.md').read_text(encoding='utf-8'),
    'common/skills/sep-prd-writer/SKILL.md': prd_writer,
    'domains/finance/knowledge/writer-step-checklist.md': writer_checklist_text,
    'common/templates/prd-draft-template.md': draft_template,
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': prd_reviewer,
}
for rel, text in display_partition_sources.items():
    for phrase in ['M7-lite', '分区闭合', '显式 else']:
        if phrase not in text:
            errors.append(f'{rel} missing display condition partition phrase: {phrase}')
for phrase in ['判定型展示字段分区闭合', '同页类型/现有文案被误伤']:
    if phrase not in prd_reviewer:
        errors.append(f'domains/finance/skills/sep-prd-reviewer/SKILL.md missing display partition enforcement phrase: {phrase}')
for rel, text in {
    'common/commands/draft.md': draft_command,
    'common/skills/sep-prd-writer/SKILL.md': prd_writer,
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': prd_reviewer,
    'common/templates/prd-draft-template.md': draft_template,
    'domains/finance/knowledge/writer-step-checklist.md': writer_checklist_text,
    'domains/finance/knowledge/requirement-analysis-spines.md': (root / 'domains/finance/knowledge/requirement-analysis-spines.md').read_text(encoding='utf-8'),
    'common/skills/sep-extract-pipeline/SKILL.md': (root / 'common/skills/sep-extract-pipeline/SKILL.md').read_text(encoding='utf-8'),
    'common/skills/sep-draft-pipeline/SKILL.md': (root / 'common/skills/sep-draft-pipeline/SKILL.md').read_text(encoding='utf-8'),
}.items():
    for phrase in ['集合化', '批次/集合', '原子性', '单条基线语义守恒', '半批成功+批次号不全', '幂等/重跑', '资源复核', '并发竞态', '特殊路径自查', '分片', '伊藤']:
        if phrase not in text:
            errors.append(f'{rel} missing collection/batch gate phrase: {phrase}')
e8_sources = {
    'domains/finance/knowledge/thinking-factors.md': (root / 'domains/finance/knowledge/thinking-factors.md').read_text(encoding='utf-8'),
    'domains/finance/templates/prd-domain-blocks.md': domain_blocks,
    'domains/finance/knowledge/writer-step-checklist.md': writer_checklist_text,
    'common/skills/sep-prd-writer/SKILL.md': prd_writer,
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': prd_reviewer,
}
for rel, text in e8_sources.items():
    for phrase in ['动态码族', '未知/发放中/超时', '客服查询', '监控告警', '自动下架']:
        if phrase not in text:
            errors.append(f'{rel} missing E8 dynamic-code/status/downstream phrase: {phrase}')
money_risk_sources = {
    'common/skills/sep-prd-writer/SKILL.md': prd_writer,
    'domains/finance/knowledge/writer-step-checklist.md': writer_checklist_text,
    'domains/finance/skills/sep-prd-reviewer/SKILL.md': prd_reviewer,
    'common/knowledge/backend-logic-checklists.md': (root / 'common/knowledge/backend-logic-checklists.md').read_text(encoding='utf-8'),
}
for rel, text in money_risk_sources.items():
    for phrase in ['金额', '资损', '保守', '代拍', '甩给产研']:
        if phrase not in text:
            errors.append(f'{rel} missing money/capital-risk self-decision phrase: {phrase}')
for phrase in ['design/<需求名>.md' + tick + ' + ' + tick + 'design/<需求名>.adversary.md', '有 design 正文但缺 adversary.md', 'adversary.md 中所有「致命洞/中等洞」', '上游风险/对抗洞（来源段：design/adversary）']:
    if phrase not in prd_reviewer:
        errors.append(f'domains/finance/skills/sep-prd-reviewer/SKILL.md missing D8 adversary-risk phrase: {phrase}')
for phrase in ['所有 L0/L1/L2/D1-D9 的 ❌ finding 都必须在本表各占一行', 'D8/D9 专表只是审计明细，不能替代 Findings 表', 'correction_count/severity 会漏算']:
    if phrase not in prd_reviewer:
        errors.append(f'domains/finance/skills/sep-prd-reviewer/SKILL.md missing metrics-counting phrase: {phrase}')
for phrase in ['D8/D9 专表只作审计明细', '必须同步进入 ' + chr(96) + '### Findings' + chr(96) + ' 表', 'correction_count/severity 会漏算']:
    if phrase not in metrics_spec_text:
        errors.append(f'common/skills/sep-prd-metrics/references/metrics-spec.md missing D8/D9 counting phrase: {phrase}')
for phrase in ['design 正文风险 + adversary 对抗洞', '对抗报告致命/中等洞/资损相关小洞']:
    if phrase not in (root / 'common/skills/sep-draft-pipeline/SKILL.md').read_text(encoding='utf-8'):
        errors.append(f'common/skills/sep-draft-pipeline/SKILL.md missing D8 adversary-risk phrase: {phrase}')
draft_contract_text = (root / 'node-contracts/scenario/draft.yaml').read_text(encoding='utf-8')
for phrase in ['adversary.md 每个致命/中等洞/资损相关小洞', '有 design 正文但缺 adversary.md 先标一般 finding']:
    if phrase not in draft_contract_text:
        errors.append(f'node-contracts/scenario/draft.yaml missing D8 adversary-risk phrase: {phrase}')
for phrase in ['集合化/批处理/扩量专项', '批次/集合键', '单条基线语义守恒', '半批成功+批次号不全', '特殊路径自查', '缺项=L1 fail']:
    if phrase not in draft_contract_text:
        errors.append(f'node-contracts/scenario/draft.yaml missing collection/batch quality gate phrase: {phrase}')
tick = chr(96)
for phrase in ['全流程 PRD 里最多只能有 1 个真正 ' + tick + '[产品]' + tick + ' 当场问题', '冗余追问/应自决', 'KB 模糊不等于可以问', '为什么够格问']:
    if phrase not in prd_reviewer:
        errors.append(f'domains/finance/skills/sep-prd-reviewer/SKILL.md missing D2 self-decision phrase: {phrase}')
for phrase in ['any source marker', '[from:code-context:*]', '[from:codegraph-evidence:*]', '[from:product]']:
    if phrase not in prd_reviewer:
        errors.append(f'domains/finance/skills/sep-prd-reviewer/SKILL.md missing D1 broad source verification phrase: {phrase}')
for phrase in ['不确定点先过自决闸', '⚠️ [代拍决策:产品]', '真不可自决且进入唯一产品问题名额']:
    if phrase not in draft_template:
        errors.append(f'common/templates/prd-draft-template.md missing uncertainty self-decision phrase: {phrase}')
for phrase in ['入表前先过自决闸', '已自决（不需人拍）', '需人定（只放过闸后的少数项）']:
    if phrase not in design_template:
        errors.append(f'common/templates/prd-design-template.md missing design self-decision table phrase: {phrase}')
for phrase in ['正文§七先过自决闸', '「已自决」子块', '全流程唯一问题名额']:
    if phrase not in design_contract_text:
        errors.append(f'node-contracts/scenario/design.yaml missing design self-decision phrase: {phrase}')
for phrase in ['积分回滚归属按兑换单所在链路自判', '材料无法判定时列 ' + chr(96) + '🏗️ 架构决策' + chr(96), '不作为 ' + chr(96) + '[产品]' + chr(96) + ' 问题']:
    if phrase not in domain_blocks:
        errors.append(f'domains/finance/templates/prd-domain-blocks.md missing refund-boundary self-decision phrase: {phrase}')
if '⚠️[需确认:研发] 积分回滚走 jd-sep 还是 fin-point-mall' in domain_blocks:
    errors.append('domains/finance/templates/prd-domain-blocks.md still hardcodes refund rollback as研发确认')
for phrase in ['任意来源标注（[from:xxx]/[来源:xxx]/[ref:xxx]）或 ⚠️ [代拍决策:产品]', '只有唯一够格问题才标 ⚠️ [需确认:产品]', '*.reasoning.md']:
    if phrase not in hooks_json:
        errors.append(f'common/hooks/hooks.json missing current source-check phrase: {phrase}')
for phrase in ['对齐 validate-prd-write.sh Check1-8.5', 'Java DO 对象', 'HTTP 方法', '积分商城禁止类名/方法名', '接口协议细节', '业务伪装技术词/实现词', 'MQ/RPC/JSF/JMQ/SOA/Redis/Tair/MySQL/ElasticSearch/worker/handler']:
    if phrase not in hooks_json:
        errors.append(f'common/hooks/hooks.json Stop prompt missing technical-term coverage phrase: {phrase}')
for phrase in ['若 PRD 是 deliver/final.md，检查全文零来源/置信度/不确定性/草稿决策残留', '[source:]/[来源:]/[出处:]/[依据:]/[参考:]/[ref:]', '过期知识/待复核/TTL到期', '代拍决策/不对就改/待确认:产品/需确认:产品']:
    if phrase not in hooks_json:
        errors.append(f'common/hooks/hooks.json missing deliver zero-marker phrase: {phrase}')
if '是否有 [from:xxx] 或 ⚠️ [需确认:产品]' in hooks_json:
    errors.append('common/hooks/hooks.json still uses stale source-check wording without代拍决策')
if 'D9 draft字段级/可开工度' not in prd_standard:
    errors.append('common/knowledge/prd-standard.md missing D9 mapping for draft L1-7/L1-8')

stale_patterns = [
    rf'{tick}chat-parser{tick} skill',
    rf'{tick}distill-extractor{tick} skill',
    r'sepknowledge:(?:chat-intake|prototype-generate|knowledge-harvest|ground-check)',
    r'sepknowledge:(?:solution-design|knowledge-distill)',
    r'执行 (?:extract|draft|deliver)-pipeline',
]
for relpath in required_mentions:
    text = (root / relpath).read_text(encoding='utf-8')
    for pattern in stale_patterns:
        if re.search(pattern, text):
            errors.append(f'{relpath}: stale skill wording matched {pattern}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Component frontmatter ---"
check "all skills and commands have valid discoverability metadata" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
errors = []

for base in [root / 'common' / 'skills', root / 'domains' / 'finance' / 'skills']:
    for skill in sorted(base.glob('*/SKILL.md')):
        text = skill.read_text(encoding='utf-8')
        if not text.startswith('---\n'):
            errors.append(f'{skill.relative_to(root)}: missing YAML frontmatter')
            continue
        end = text.find('\n---', 4)
        if end < 0:
            errors.append(f'{skill.relative_to(root)}: missing closing frontmatter')
            continue
        try:
            data = yaml.safe_load(text[4:end]) or {}
        except Exception as exc:
            errors.append(f'{skill.relative_to(root)}: bad frontmatter YAML: {exc}')
            continue
        if data.get('name') != skill.parent.name:
            errors.append(f'{skill.relative_to(root)}: name={data.get("name")} != dir={skill.parent.name}')
        if not data.get('description'):
            errors.append(f'{skill.relative_to(root)}: missing description')

for base in [root / 'common' / 'commands', root / 'domains' / 'finance' / 'commands']:
    for command in sorted(base.glob('*.md')):
        text = command.read_text(encoding='utf-8')
        if not text.startswith('---\n'):
            errors.append(f'{command.relative_to(root)}: missing YAML frontmatter')
            continue
        end = text.find('\n---', 4)
        if end < 0:
            errors.append(f'{command.relative_to(root)}: missing closing frontmatter')
            continue
        try:
            data = yaml.safe_load(text[4:end]) or {}
        except Exception as exc:
            errors.append(f'{command.relative_to(root)}: bad frontmatter YAML: {exc}')
            continue
        for key in ['description', 'argument-hint', 'allowed-tools']:
            if key not in data:
                errors.append(f'{command.relative_to(root)}: missing {key}')
        if not isinstance(data.get('allowed-tools'), list):
            errors.append(f'{command.relative_to(root)}: allowed-tools is not a list')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "run-all includes every test suite" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
tests_dir = root / 'tests'
all_tests = {path.name for path in tests_dir.glob('test-*.sh')}
run_all = (tests_dir / 'run-all.sh').read_text(encoding='utf-8')
referenced = set()
for line in run_all.splitlines():
    marker = chr(36) + 'SCRIPT_DIR/'
    if marker not in line:
        continue
    tail = line.split(marker, 1)[1]
    name = tail.split(chr(34), 1)[0].split(' ', 1)[0]
    if name.startswith('test-') and name.endswith('.sh'):
        referenced.add(name)
missing = sorted(all_tests - referenced)
stale = sorted(referenced - all_tests)
errors = []
expected_prd_suite = 'run_suite ' + chr(34) + 'PRD unit tests' + chr(34) + ' ' + chr(34) + chr(36) + 'SCRIPT_DIR/run-prd.sh' + chr(34)
if expected_prd_suite not in run_all:
    errors.append('tests/run-all.sh must run run-prd.sh through run_suite for final aggregation')
if missing:
    errors.append(f'tests/run-all.sh missing suites: {missing}')
if stale:
    errors.append(f'tests/run-all.sh references missing suites: {stale}')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Core path references ---"
check "migration-era stale paths are not reintroduced" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
errors = []
stale_paths = [
    'common/agents/language-compliance.md',
    'domains/finance/agents/architecture-mapper.md',
    'applications/domains',
    'common/domains/applications/node-contracts/pipeline-templates',
]
scan_roots = [
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / '_meta',
    root / 'common',
    root / 'domains',
    root / 'node-contracts',
    root / 'pipeline-templates',
]
for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*'))
    for path in paths:
        if not path.is_file() or path.suffix not in {'.md', '.yaml', '.yml', '.json'}:
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for stale in stale_paths:
            if stale in text:
                errors.append(f'{path.relative_to(root)} contains stale migrated path: {stale}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "deterministic backtick path references exist" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []
prefixes = (
    'common/', 'domains/', 'applications/', 'node-contracts/',
    'pipeline-templates/', '_meta/', 'tests/', 'docs/migration/',
    'asset-index.yaml', '.codex-plugin/', '.claude-plugin/'
)
tick = chr(96)
scan_roots = [
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / '_meta',
    root / 'common' / 'commands',
    root / 'domains' / 'finance' / 'commands',
    root / 'common' / 'skills',
    root / 'domains' / 'finance' / 'skills',
    root / 'node-contracts',
    root / 'pipeline-templates',
    root / 'common' / 'README.md',
    root / 'domains' / 'finance' / 'README.md',
    root / 'tests',
]

for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*'))
    for path in paths:
        if not path.is_file() or path.suffix not in {'.md', '.yaml', '.yml', '.sh'}:
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for token in re.findall(tick + r'([^' + tick + r']+)' + tick, text):
            token = token.strip()
            if not token.startswith(prefixes):
                continue
            if any(char in token for char in '<>{}*$| '):
                continue
            if token.endswith('/...') or '...' in token or '…' in token:
                continue
            ref = token.rstrip('.,;:，。；、')
            ref = re.sub(r'[:#]L?\d+.*$', '', ref)
            target = root / ref
            ok = target.is_dir() if ref.endswith('/') else target.exists()
            if not ok:
                errors.append(f'{path.relative_to(root)}: missing path reference {token!r} -> {ref}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "warning annotations do not masquerade as markdown links" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []
scan_roots = [
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / '_meta',
    root / 'common',
    root / 'domains',
    root / 'applications',
    root / 'node-contracts',
    root / 'pipeline-templates',
]
for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*'))
    for path in paths:
        if not path.is_file() or path.suffix not in {'.md', '.yaml', '.yml'}:
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for match in re.finditer(r'⚠️\[[^\]]+\]\([^)]*\)', text):
            errors.append(f'{path.relative_to(root)} contains warning annotation as markdown link: {match.group(0)}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "core markdown links resolve" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []
scan_roots = [
    root / 'AGENTS.md',
    root / 'CLAUDE.md',
    root / 'README.md',
    root / '_meta',
    root / 'common',
    root / 'domains',
    root / 'applications',
    root / 'node-contracts',
    root / 'pipeline-templates',
]
for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*.md'))
    for path in paths:
        if not path.is_file() or path.suffix != '.md':
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for match in re.finditer(r'!?\[[^\]\n]+\]\(([^)\n]+)\)', text):
            raw = match.group(1).strip().split()[0]
            if not raw or raw.startswith(('#', 'http://', 'https://', 'mailto:')):
                continue
            if any(char in raw for char in '<>{}*') or '...' in raw or '…' in raw:
                continue
            ref = raw.split('#', 1)[0]
            if not ref:
                continue
            target = (path.parent / ref).resolve() if not ref.startswith('/') else Path(ref)
            try:
                rel = target.relative_to(root.resolve())
            except Exception:
                continue
            if not (root / rel).exists():
                errors.append(f'{path.relative_to(root)}: broken markdown link {raw} -> {rel}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "commands that invoke skills allow the Skill tool" "python3 - <<'PY'
from pathlib import Path
import ast
import re
import sys

root = Path('$ROOT')
errors = []
for path in sorted((root / 'common' / 'commands').glob('*.md')) + sorted((root / 'domains' / 'finance' / 'commands').glob('*.md')):
    text = path.read_text(encoding='utf-8')
    frontmatter = text.split('---', 2)[1] if text.startswith('---') and text.count('---') >= 2 else ''
    match = re.search(r'allowed-tools:\s*(\[[^\n]*\])', frontmatter)
    tools = ast.literal_eval(match.group(1)) if match else []
    body = text.split('---', 2)[2] if text.startswith('---') and text.count('---') >= 2 else text
    invokes_skill = re.search(r'\bsep-[a-z0-9-]+\s+skill\b|/skills/sep-', body) is not None
    if invokes_skill and 'Skill' not in tools:
        errors.append(f'{path.relative_to(root)} invokes a skill but allowed-tools lacks Skill')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Skill naming drift ---"
check "core docs do not use legacy skill namespaces" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []
tick = chr(96)
patterns = [
    (r'sepknowledge:', 'legacy sepknowledge namespace'),
    (re.escape(tick + 'chat-parser' + tick + ' skill'), 'bare chat-parser skill name'),
    (re.escape(tick + 'distill-extractor' + tick + ' skill'), 'bare distill-extractor skill name'),
    (r'执行 (?:extract|draft|deliver)-pipeline', 'bare pipeline skill name'),
]
scan_roots = [
    root / 'common' / 'commands',
    root / 'domains' / 'finance' / 'commands',
    root / 'common' / 'skills',
    root / 'domains' / 'finance' / 'skills',
    root / 'common' / 'README.md',
    root / 'domains' / 'finance' / 'README.md',
]
for base in scan_roots:
    paths = [base] if base.is_file() else list(base.rglob('*'))
    for path in paths:
        if not path.is_file() or path.suffix != '.md':
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        for pattern, label in patterns:
            if re.search(pattern, text):
                errors.append(f'{path.relative_to(root)} uses {label}: {pattern}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "skill frontmatter names match directories" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
errors = []
for path in sorted((root / 'common' / 'skills').glob('*/SKILL.md')) + sorted((root / 'domains' / 'finance' / 'skills').glob('*/SKILL.md')):
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---') or text.count('---') < 2:
        errors.append(f'{path.relative_to(root)} missing YAML frontmatter')
        continue
    frontmatter = text.split('---', 2)[1]
    name_match = re.search(r'^name:\s*([^\n]+)', frontmatter, re.M)
    if not name_match:
        errors.append(f'{path.relative_to(root)} missing name')
    elif name_match.group(1).strip() != path.parent.name:
        errors.append(f'{path.relative_to(root)} name {name_match.group(1).strip()} != directory {path.parent.name}')
    if not re.search(r'^description:\s*\S', frontmatter, re.M):
        errors.append(f'{path.relative_to(root)} missing description')
    if 'when_to_use:' not in frontmatter:
        errors.append(f'{path.relative_to(root)} missing when_to_use')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "Codex skill bridge frontmatter matches canonical skills" "python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path('$ROOT')
canonical_by_name = {}
for base in [root / 'common' / 'skills', root / 'domains' / 'finance' / 'skills']:
    for path in base.glob('*/SKILL.md'):
        canonical_by_name[path.parent.name] = path

def frontmatter(path):
    text = path.read_text(encoding='utf-8')
    match = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not match:
        raise AssertionError(f'{path.relative_to(root)} missing YAML frontmatter')
    return match.group(1)

errors = []
for bridge in sorted((root / 'skills').glob('*/SKILL.md')):
    canonical = canonical_by_name.get(bridge.parent.name)
    if canonical is None:
        errors.append(f'{bridge.relative_to(root)} missing canonical skill')
        continue
    if frontmatter(bridge) != frontmatter(canonical):
        errors.append(f'{bridge.relative_to(root)} frontmatter differs from {canonical.relative_to(root)}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "execution skills declare required tool boundaries" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
required = {
    'common/skills/sep-extract-pipeline/SKILL.md': {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'Agent', 'TodoWrite', 'Skill'},
    'common/skills/sep-draft-pipeline/SKILL.md': {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'Agent', 'TodoWrite', 'Skill'},
    'common/skills/sep-deliver-pipeline/SKILL.md': {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'Agent', 'TodoWrite', 'Skill'},
    'common/skills/sep-prd-metrics/SKILL.md': {'Read', 'Write', 'Bash', 'Grep', 'Glob'},
    'domains/finance/skills/sep-prototype-generate/SKILL.md': {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'Agent', 'TodoWrite'},
    'domains/finance/skills/sep-solution-design/SKILL.md': {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'Agent', 'TodoWrite'},
    'domains/finance/skills/sep-knowledge-harvest/SKILL.md': {'Read', 'Write', 'Edit', 'Grep', 'Glob', 'Bash', 'Agent', 'TodoWrite'},
}
errors = []
for rel, expected in required.items():
    path = root / rel
    frontmatter = yaml.safe_load(path.read_text(encoding='utf-8').split('---', 2)[1]) or {}
    actual = set(frontmatter.get('allowed-tools') or [])
    missing = sorted(expected - actual)
    if missing:
        errors.append(f'{rel} allowed-tools missing: {missing}')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "agent frontmatter names match files" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
errors = []
for path in sorted((root / 'common' / 'agents').glob('*.md')) + sorted((root / 'domains' / 'finance' / 'agents').glob('*.md')):
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---\n') or text.count('---') < 2:
        errors.append(f'{path.relative_to(root)} missing YAML frontmatter')
        continue
    try:
        frontmatter = yaml.safe_load(text.split('---', 2)[1]) or {}
    except Exception as exc:
        errors.append(f'{path.relative_to(root)} bad frontmatter YAML: {exc}')
        continue
    if frontmatter.get('name') != path.stem:
        errors.append(f'{path.relative_to(root)} name {frontmatter.get("name")} != file stem {path.stem}')
    for key in ['description', 'model', 'color', 'tools']:
        if key not in frontmatter:
            errors.append(f'{path.relative_to(root)} missing {key}')
    if not isinstance(frontmatter.get('tools'), list) or not frontmatter.get('tools'):
        errors.append(f'{path.relative_to(root)} tools must be a non-empty list')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Metrics command docs ---"
check "metrics collect example keeps meta JSON separate from stderr" "python3 - <<'PY'
from pathlib import Path
import sys

root = Path('$ROOT')
skill = root / 'common' / 'skills' / 'sep-prd-metrics' / 'SKILL.md'
text = skill.read_text(encoding='utf-8')
errors = []
if '2> metrics.meta.json' in text:
    errors.append('collect example redirects stderr into metrics.meta.json')
if '--meta-out metrics.meta.json > metrics.json 2> metrics.collect.stderr.json' not in text:
    errors.append('collect example missing safe meta/stderr split')
if 'metrics.collect.stderr.json' not in text:
    errors.append('stderr log path is not documented')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "metrics detect and parse Codex sessions" "python3 - <<'PY'
from pathlib import Path
import json
import os
import sys
import tempfile

repo = Path('$ROOT')
sys.path.insert(0, str(repo / 'common' / 'skills' / 'sep-prd-metrics' / 'scripts'))
import probe
import _lib

errors = []
with tempfile.TemporaryDirectory() as tmp:
    tmp_path = Path(tmp)
    home = tmp_path / 'home'
    project = tmp_path / 'project'
    project.mkdir(parents=True)
    session_dir = home / '.codex' / 'sessions' / '2026' / '08' / '16'
    session_dir.mkdir(parents=True)
    session_file = session_dir / 'rollout.jsonl'
    rows = [
        {'timestamp': '2026-08-16T00:00:00.000Z', 'type': 'session_meta', 'payload': {'cwd': str(project)}},
        {'timestamp': '2026-08-16T00:00:01.000Z', 'type': 'turn_context', 'payload': {'cwd': str(project), 'workspace_roots': [str(project)], 'model': 'GPT-5.5'}},
        {'timestamp': '2026-08-16T00:00:02.000Z', 'type': 'response_item', 'payload': {'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': 'PRD-2026-999'}]}},
        {'timestamp': '2026-08-16T00:00:03.000Z', 'type': 'event_msg', 'payload': {'type': 'token_count', 'info': {'last_token_usage': {'input_tokens': 100, 'cached_input_tokens': 20, 'cache_write_input_tokens': 5, 'output_tokens': 7, 'reasoning_output_tokens': 0, 'total_tokens': 132}}}},
    ]
    session_file.write_text('\n'.join(json.dumps(row, ensure_ascii=False) for row in rows) + '\n', encoding='utf-8')
    os.environ['HOME'] = str(home)
    manifest = probe.probe(str(project))
    tx_source = manifest['sources']['transcripts']
    codex = tx_source.get('providers', {}).get('codex') or {}
    if tx_source.get('count') != 1 or codex.get('count') != 1:
        errors.append(f'probe did not count Codex session: {tx_source}')
    by_prd, unpriced = _lib.scan_transcripts(tx_source)
    tx = by_prd.get('PRD-2026-999') or {}
    expected = {'input_tokens': 75, 'cache_read_tokens': 20, 'cache_creation_tokens': 5, 'output_tokens': 7}
    for key, value in expected.items():
        if tx.get(key) != value:
            errors.append(f'{key} expected {value}, got {tx.get(key)}')
    if tx.get('sessions') != 1 or tx.get('assistant_turns') != 1:
        errors.append(f'Codex session/turn count wrong: {tx}')
    if unpriced.get('GPT-5.5') != 1:
        errors.append(f'Codex unknown model should be flagged unpriced once: {unpriced}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "--- Node contract wiring ---"
check "YAML text scalars keep literal hash markers" "python3 - <<'PY'
from pathlib import Path
import re
import sys
import yaml

root = Path('$ROOT')
errors = []

scan_roots = [root / 'node-contracts', root / 'pipeline-templates', root / '_meta']
for base in scan_roots:
    for path in sorted(base.rglob('*.yaml')) + sorted(base.rglob('*.yml')):
        rel = path.relative_to(root)
        text = path.read_text(encoding='utf-8')
        try:
            yaml.safe_load(text)
        except Exception as exc:
            errors.append(f'{rel}: YAML parse failed: {exc}')
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.lstrip()
            if not stripped.startswith('- '):
                continue
            scalar = stripped[2:].strip()
            if not scalar or scalar[0] in '\"\'[{':
                continue
            if re.search(r'\s#\S', scalar):
                errors.append(f'{rel}:{lineno}: unquoted YAML list scalar contains a literal hash marker')

prototype = yaml.safe_load((root / 'node-contracts/scenario/prototype.yaml').read_text(encoding='utf-8')) or {}
constraints = prototype.get('constraints') or []
if not any('#13：PRD 阶段产物与知识分离' in item for item in constraints):
    errors.append('node-contracts/scenario/prototype.yaml: constraint lost literal #13 marker after YAML parsing')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

check "node contracts reference existing commands, skills, and templates" "python3 - <<'PY'
from pathlib import Path
import sys
import yaml

root = Path('$ROOT')
errors = []

skill_names = {
    'common': {p.parent.name for p in (root / 'common' / 'skills').glob('*/SKILL.md')},
    'domains/finance': {p.parent.name for p in (root / 'domains' / 'finance' / 'skills').glob('*/SKILL.md')},
}
command_names = {
    p.stem
    for base in [root / 'common' / 'commands', root / 'domains' / 'finance' / 'commands']
    for p in base.glob('*.md')
}

def load(path):
    return yaml.safe_load(path.read_text(encoding='utf-8')) or {}

def check_skill(path, obj, context):
    if not isinstance(obj, dict):
        return
    pack = obj.get('pack')
    name = obj.get('name')
    if pack and name and name not in skill_names.get(pack, set()):
        errors.append(f'{path.relative_to(root)}: {context} missing skill {pack}/{name}')

for path in (root / 'node-contracts').rglob('*.yaml'):
    data = load(path)
    check_skill(path, data.get('primarySkill'), 'primarySkill')
    for key in ['additionalSkills', 'additionalAgents']:
        for item in data.get(key, []) or []:
            check_skill(path, item, key)

for path in (root / 'node-contracts' / 'scenario').glob('*.yaml'):
    data = load(path)
    node = data.get('node')
    if data.get('kind') != 'scenario':
        errors.append(f'{path.relative_to(root)}: kind must be scenario')
    if 'phase' not in data:
        errors.append(f'{path.relative_to(root)}: scenario contract missing phase')
    if node not in command_names:
        errors.append(f'{path.relative_to(root)}: command /{node} missing')

for path in (root / 'node-contracts' / 'program').glob('*.yaml'):
    data = load(path)
    node = data.get('node')
    if data.get('kind') != 'program':
        errors.append(f'{path.relative_to(root)}: kind must be program')
    if node not in command_names:
        errors.append(f'{path.relative_to(root)}: command /{node} missing')

for path in (root / 'pipeline-templates').glob('*.yaml'):
    data = load(path)
    declared_contracts = set()
    node_ids = {item.get('id') for item in data.get('nodes', []) or []}
    program_ids = {item.get('id') for item in data.get('program', []) or []}
    entry = (data.get('entry') or '').lstrip('/')
    if entry and entry not in command_names:
        errors.append(f'{path.relative_to(root)}: entry command /{entry} missing')
    if entry and entry not in node_ids:
        errors.append(f'{path.relative_to(root)}: entry /{entry} is not a scenario node id')

    for item in (data.get('nodes', []) or []) + (data.get('program', []) or []):
        contract = item.get('contract')
        if contract:
            declared_contracts.add(contract)
        if contract and not (root / contract).is_file():
            errors.append(f'{path.relative_to(root)}: contract missing {contract}')
            continue
        if contract:
            contract_node = load(root / contract).get('node')
            if item.get('id') != contract_node:
                errors.append(f'{path.relative_to(root)}: id {item.get("id")} != contract node {contract_node} ({contract})')
            contract_data = load(root / contract)
            if 'manualConfirmation' in item and item.get('manualConfirmation') != contract_data.get('manualConfirmation'):
                errors.append(f'{path.relative_to(root)}: node {item.get("id")} manualConfirmation {item.get("manualConfirmation")} != contract {contract_data.get("manualConfirmation")}')
            if bool(item.get('optional', False)) != bool(contract_data.get('optional', False)):
                errors.append(f'{path.relative_to(root)}: node {item.get("id")} optional {item.get("optional", False)} != contract {contract_data.get("optional", False)}')

    for item in data.get('nodes', []) or []:
        for dep in item.get('dependsOn', []) or []:
            if dep not in node_ids:
                errors.append(f'{path.relative_to(root)}: node {item.get("id")} depends on missing node {dep}')
    for item in data.get('program', []) or []:
        after = item.get('after')
        if after and after not in node_ids and after not in program_ids:
            errors.append(f'{path.relative_to(root)}: program {item.get("id")} after missing node/program {after}')

    expected_contracts = {
        str(contract.relative_to(root))
        for contract in (root / 'node-contracts').rglob('*.yaml')
    }
    missing_contracts = sorted(expected_contracts - declared_contracts)
    if missing_contracts:
        errors.append(f'{path.relative_to(root)}: pipeline does not declare contracts {missing_contracts}')

asset_index = load(root / 'asset-index.yaml')
pipeline_descriptions = ' '.join(
    item.get('description', '')
    for item in asset_index.get('pipelineTemplates', []) or []
)
for required in ['design', 'prototype', 'sync-core']:
    if required not in pipeline_descriptions:
        errors.append(f'asset-index.yaml: pipelineTemplates description missing {required}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

#!/usr/bin/env bash
# Test: active workflow files must be workspace-portable, not tied to one local path.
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

echo "=== Test Suite: workflow portability ==="

echo ""
echo "--- Hardcoded local paths ---"
check "workflows do not hardcode /Users paths" "! grep -R '/Users/.*/realprd' '$SCRIPT_DIR/.claude/workflows' '$SCRIPT_DIR/tests' --include='*.js' --include='*.workflow.js'"
check "repo files do not expose developer-local home paths" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
local_user = 'cuizhaoming' + '1'
needle = '/Users/' + local_user
ignored_prefixes = {
    Path('.git'),
}
hits = []
for path in root.rglob('*'):
    if not path.is_file():
        continue
    rel = path.relative_to(root)
    if any(rel == prefix or prefix in rel.parents for prefix in ignored_prefixes):
        continue
    try:
        text = path.read_text(errors='ignore')
    except OSError:
        continue
    if needle in text:
        hits.append(str(rel))
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"
check "repo files do not expose developer-local project paths" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
project_name = 'real' + 'prd'
user_root = '/' + 'Users/'
tilde_project = '~/' + 'Documents/trae_projects/' + project_name
absolute_project_re = re.compile(re.escape(user_root) + r'\S*' + re.escape(project_name))
ignored_prefixes = {Path('.git')}
ignored_files = {Path('tests/test-workflow-portability.sh')}
hits = []
for path in root.rglob('*'):
    if not path.is_file():
        continue
    rel = path.relative_to(root)
    if rel in ignored_files:
        continue
    if any(rel == prefix or prefix in rel.parents for prefix in ignored_prefixes):
        continue
    try:
        text = path.read_text(errors='ignore')
    except OSError:
        continue
    if tilde_project in text or absolute_project_re.search(text):
        hits.append(str(rel))
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"
check "repo files do not expose developer git identity" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
local_user = 'cuizhaoming' + '1'
needles = [local_user, local_user + '@', 'user.email="' + local_user, 'user.name="' + local_user]
hits = []
for path in root.rglob('*'):
    if not path.is_file():
        continue
    rel = path.relative_to(root)
    if Path('.git') in rel.parents:
        continue
    text = path.read_text(errors='ignore')
    if any(needle in text for needle in needles):
        hits.append(str(rel))
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"
check "PRD metadata does not use absolute source_brd paths" "! grep -R 'source_brd:[[:space:]]*/' '$SCRIPT_DIR/docs/prd' --include='meta.yaml'"
check "raw fetch helper does not hardcode /Users paths" "! grep -q '/Users/.*/realprd' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh'"
check "raw fetch helper derives paths from script directory" "grep -q 'SCRIPT_DIR=.*0:A:h' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh' && grep -q 'RAWDIR=.*SCRIPT_DIR' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh'"
check "raw fetch helper uses configurable temp directory" "grep -q 'JOYSPACE_TMPDIR' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh' && grep -q 'TMPROOT=.*TMPDIR' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh' && ! grep -q 'TMPF=\"/tmp/' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh'"
check "raw fetch helper keeps logs outside raw cache by default" "python3 - <<'PY'
from pathlib import Path
text = Path('$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh').read_text()
assert 'JOYSPACE_FETCH_LOG' in text
assert 'realprd_joyspace_fetch.log' in text
assert 'RAWDIR/_fetch.log' not in text
PY"
check "raw fetch helper keeps credentials and bridge configurable" "grep -q 'JOYCLAW_BRIDGE' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh' && grep -q 'OPENCLAW_GATEWAY_TOKEN:=' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh' && ! grep -q '^export OPENCLAW_GATEWAY_TOKEN=' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh'"
check "raw fetch helper fails fast when bridge is missing" "grep -q 'joyclaw bridge not found' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh' && grep -q 'Set JOYCLAW_BRIDGE=' '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh'"
if command -v zsh >/dev/null 2>&1; then
  check "raw fetch helper parses as zsh" "zsh -n '$SCRIPT_DIR/docs/prd-sources/raw/_fetch.sh'"
else
  echo "  ℹ️ SKIP: raw fetch zsh syntax check (zsh not installed)"
fi
check "each workflow derives paths from process.cwd" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
workflow_paths = sorted((root / '.claude/workflows').glob('*.js')) + sorted((root / 'tests').glob('*.workflow.js'))
bad = []
for path in workflow_paths:
    text = path.read_text(errors='ignore')
    if 'process.cwd()' not in text:
        bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "workflows do not point to active agents directory" "! grep -R 'agents/\*\.md\|agents/[^_]\|agents\.md' '$SCRIPT_DIR/.claude/workflows' '$SCRIPT_DIR/tests' --include='*.js' --include='*.workflow.js'"
check "workflows do not hardcode stale code snapshots" "! grep -R 'c31bdc97f\|775 Java files\|2026-05-28' '$SCRIPT_DIR/.claude/workflows' '$SCRIPT_DIR/tests' --include='*.js' --include='*.workflow.js'"
check "embedded-KB workflows declare frozen snapshot boundary" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / '.claude/workflows').glob('*.js')):
    text = path.read_text(errors='ignore')
    if 'const KB =' in text and 'frozenKnowledge: true' not in text:
        bad.append(str(path.relative_to(root)))
    if 'const KB =' in text and '不得作为当前知识库事实源' not in text:
        bad.append(f'{path.relative_to(root)} missing frozen note')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "agentic workflows declare read-only advisory boundary" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
workflow_paths = sorted((root / '.claude/workflows').glob('*.js')) + sorted((root / 'tests').glob('*.workflow.js'))
bad = []
for path in workflow_paths:
    text = path.read_text(errors='ignore')
    if 'agent(' not in text:
        continue
    missing = [token for token in ('readOnly: true', 'advisoryOnly: true', 'writeBoundaryNote') if token not in text]
    if missing:
        bad.append(str(path.relative_to(root)) + ' missing ' + ', '.join(missing))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "workflow prompts forbid direct knowledge writes" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
workflow_paths = sorted((root / '.claude/workflows').glob('*.js')) + sorted((root / 'tests').glob('*.workflow.js'))
bad = []
for path in workflow_paths:
    text = path.read_text(errors='ignore')
    if 'agent(' not in text:
        continue
    has_no_write = any(token in text for token in (
        '不写入 knowledge/',
        '不写知识库',
        'do not update knowledge/',
        'do not update knowledge/core',
    ))
    if not has_no_write:
        bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "workflow findings route through owning commands" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
workflow_paths = sorted((root / '.claude/workflows').glob('*.js')) + sorted((root / 'tests').glob('*.workflow.js'))
owning_commands = ('/sync-core', '/ground-check', '/distill', '/learn', '/harvest', '/intake')
bad = []
for path in workflow_paths:
    text = path.read_text(errors='ignore')
    if 'agent(' not in text:
        continue
    if not any(command in text for command in owning_commands):
        bad.append(str(path.relative_to(root)))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "workflow README declares advisory boundaries" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
readme = root / '.claude/workflows/README.md'
text = readme.read_text(errors='ignore') if readme.is_file() else ''
required = [
    '只读 advisory',
    '不得直接编辑',
    '嵌入式 KB',
    '不得作为当前业务事实源',
    '/sync-core',
    '/ground-check',
    '/distill',
    '/learn',
    '/intake',
    '/harvest',
    'process.cwd()',
]
missing = [token for token in required if token not in text]
if missing:
    print('missing workflow README tokens: ' + ', '.join(missing))
    raise SystemExit(1)
PY"
check "README exposes workflow and deliverables boundaries" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
text = (root / 'README.md').read_text(errors='ignore')
required = [
    '.claude/workflows/',
    '可选只读研究/评估 workflow',
    'advisory，不写知识库',
    'deliverables/',
    '非当前运行入口',
]
missing = [token for token in required if token not in text]
if missing:
    print('missing README directory boundary tokens: ' + ', '.join(missing))
    raise SystemExit(1)
PY"
check "LangGraph migration plan reflects current phase-0 baseline" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
text = (root / 'docs/langgraph-migration-plan.md').read_text(errors='ignore')
required = [
    '阶段 0 已部分落地',
    'engine/hello_graph.py',
    'engine/requirements.txt',
    '已有 Git 仓库与基线提交',
    '不要在仓库根保留 ' + chr(96) + '.venv/' + chr(96),
]
forbidden = [
    '无（非 git 仓库）',
    'Python 环境 | **无（0 个 py 文件）**',
    '动手前必须先 ' + chr(96) + 'git init' + chr(96),
]
missing = [token for token in required if token not in text]
stale = [token for token in forbidden if token in text]
if missing or stale:
    if missing:
        print('missing LangGraph plan tokens: ' + ', '.join(missing))
    if stale:
        print('stale LangGraph plan tokens: ' + ', '.join(stale))
    raise SystemExit(1)
PY"

echo ""
echo "--- Historical reference boundaries ---"
check "historical research docs declare non-authoritative boundary" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
required = {
    'docs/prd-sources/README.md': ['不是当前业务事实源', 'knowledge/core/', '/distill', '/ground-check', '只有终版 PRD 已评审通过且上线落地才走', '/harvest'],
    'docs/prd-sources/validation/README.md': ['不是当前业务事实源', '不是当前执行指令源', 'knowledge/core/', '/ground-check', '/sync-core'],
    'docs/superpowers/README.md': ['不是当前业务事实源', '不是当前执行指令源', 'knowledge/core/', 'owning command'],
}
bad = []
for rel, tokens in required.items():
    path = root / rel
    if not path.is_file():
        bad.append(rel + ' missing')
        continue
    text = path.read_text(errors='ignore')
    missing = [token for token in tokens if token not in text]
    if missing:
        bad.append(rel + ' missing ' + ', '.join(missing))
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "historical plans do not expose active worker directives" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'docs/superpowers/plans').glob('*.md')):
    text = path.read_text(errors='ignore')
    head = '\n'.join(text.splitlines()[:8])
    if '历史参考' not in head or '不是当前执行指令源' not in head:
        bad.append(f'{path.relative_to(root)} missing historical boundary header')
    if re.search(r'For agentic workers|REQUIRED SUB-SKILL|Use superpowers:', text):
        bad.append(f'{path.relative_to(root)} keeps active worker directive')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "historical specs declare non-authoritative boundary" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
bad = []
for path in sorted((root / 'docs/superpowers/specs').glob('*.md')):
    text = path.read_text(errors='ignore')
    head = '\n'.join(text.splitlines()[:5])
    for token in ('历史参考', '不是当前业务事实源', '不是当前执行指令源', 'docs/superpowers/README.md', 'commands/', 'skills/', 'hooks/', 'knowledge/'):
        if token not in head:
            bad.append(f'{path.relative_to(root)} missing {token}')
            break
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

echo ""
echo "--- Referenced inputs ---"
check "nonfunc mining raw PRD inputs exist" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
workflow = root / '.claude/workflows/nonfunc-mining.js'
text = workflow.read_text(errors='ignore')
doc_ids = []
for block in re.findall(r'files:\\s*\\[([^\\]]*)\\]', text, flags=re.S):
    doc_ids.extend(re.findall(r\"'([^']+)'\", block))
missing = [doc_id for doc_id in doc_ids if not (root / 'docs/prd-sources/raw' / f'{doc_id}.full.md').is_file()]
if not doc_ids or missing:
    print('missing raw PRDs:', missing)
    raise SystemExit(1)
PY"
check "raw JoySpace JSON caches are valid" "python3 - <<'PY'
from pathlib import Path
import json

root = Path('$SCRIPT_DIR')
errors = []
for path in sorted((root / 'docs/prd-sources/raw').glob('*.json')):
    try:
        data = json.loads(path.read_text(errors='ignore'))
    except Exception as exc:
        errors.append(f'{path.name}: invalid JSON: {exc}')
        continue
    if not isinstance(data, dict) or not data.get('text'):
        errors.append(f'{path.name}: missing non-empty text')
if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
PY"
check "core semantic audit modules exist" "python3 - <<'PY'
from pathlib import Path
import re

root = Path('$SCRIPT_DIR')
workflow = root / 'tests/core-semantic-audit.workflow.js'
text = workflow.read_text(errors='ignore')
match = re.search(r'const MODULES = \\[(.*?)\\]', text, flags=re.S)
modules = re.findall(r\"'([^']+)'\", match.group(1)) if match else []
missing = [module for module in modules if not (root / 'knowledge/core' / f'{module}.md').is_file()]
if not modules or missing:
    print('missing core modules:', missing)
    raise SystemExit(1)
PY"
check "core semantic audit source snapshot exists" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
snapshot = root / 'knowledge/code-context/virtual-card-sdk'
if not snapshot.is_dir() or not any(snapshot.rglob('*.java')):
    raise SystemExit('missing virtual-card-sdk Java source snapshot')
PY"
check "code context documents source snapshot path boundary" "python3 - <<'PY'
from pathlib import Path

root = Path('$SCRIPT_DIR')
index = root / 'knowledge/code-context/index.md'
text = index.read_text(errors='ignore') if index.is_file() else ''
required = [
    'RealPRD ' + chr(96) + '/draft' + chr(96),
    '只读源码快照',
    '个人本机路径',
    '不是 RealPRD 的安装路径',
    'PRD/知识产出不得引用',
    '/sync-core',
    '/ground-check',
]
missing = [token for token in required if token not in text]
if missing:
    print('missing code-context boundary tokens: ' + ', '.join(missing))
    raise SystemExit(1)
if 'prd-structurizer' in text:
    raise SystemExit('stale prd-structurizer wording remains')
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

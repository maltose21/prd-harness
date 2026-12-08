#!/usr/bin/env bash
# Test suite for self-decision-first question routing rules.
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

echo "=== Test Suite: question routing rules ==="

check "CLAUDE has self-decision gate" "grep -q '第0关：自决优先闸' '$SCRIPT_DIR/CLAUDE.md' && grep -q 'reality-grounding.md' '$SCRIPT_DIR/CLAUDE.md'"
check "AGENTS has self-decision gate" "grep -q '第0关：自决优先闸' '$SCRIPT_DIR/AGENTS.md' && grep -q 'reality-grounding.md' '$SCRIPT_DIR/AGENTS.md'"
check "self-decision gate cannot write knowledge" "grep -q '只写入当期 extract/draft 产物' '$SCRIPT_DIR/CLAUDE.md' && grep -q 'PRD 阶段不得借“自决”写入知识库' '$SCRIPT_DIR/AGENTS.md' && ! grep -q '确定的直接写入并标来源' '$SCRIPT_DIR/CLAUDE.md' '$SCRIPT_DIR/AGENTS.md'"
check "process rules describe AI delegate marker" "grep -q '代拍:基于' '$SCRIPT_DIR/knowledge/process/prd-rules-detail.md'"
check "extract command requires self-decision gate" "grep -q '第0关自决闸' '$SCRIPT_DIR/commands/extract.md'"
check "extract pipeline removes self-answerable questions" "grep -q '从问题清单移除' '$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md'"
check "draft entry keeps self-decision completion wording" "grep -q '可自决项已代拍并留否决' '$SCRIPT_DIR/commands/draft.md' && grep -q '可自决项已代拍并留否决' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md' && ! grep -q '问题全部回答' '$SCRIPT_DIR/commands/draft.md' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md'"
check "question router starts from step 0" "grep -q '0\. \*\*Can we decide it from evidence' '$SCRIPT_DIR/skills/card-question-router/SKILL.md'"
check "question router removed old PM-alone criterion" "! grep -q 'Can PM answer alone' '$SCRIPT_DIR/skills/card-question-router/SKILL.md'"
check "question router uses subjective-decision criterion" "grep -q '只有人的主观意图、业务取舍、外部优先级' '$SCRIPT_DIR/skills/card-question-router/SKILL.md'"
check "public docs describe self-decision before asking" "grep -q '先代拍并留否决' '$SCRIPT_DIR/README.md' && grep -q '第0关自决闸' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' && grep -q '第0关自决闸' '$SCRIPT_DIR/docs/sharing-flow.mmd' && grep -q '第0关自决闸' '$SCRIPT_DIR/docs/workflow.mmd'"

check "active routing docs do not keep fixed five-question blocker" "python3 - <<'PY'
from pathlib import Path
import re
root = Path('$SCRIPT_DIR')
files = [
    root / 'CLAUDE.md',
    root / 'AGENTS.md',
    root / 'commands' / 'extract.md',
    root / 'skills' / 'card-extract-pipeline' / 'SKILL.md',
    root / 'skills' / 'card-question-router' / 'SKILL.md',
    root / 'knowledge' / 'process' / 'prd-rules-detail.md',
    root / 'README.md',
    root / 'docs' / 'sharing-flow.mmd',
    root / 'docs' / 'workflow.mmd',
    root / 'docs' / 'sharing-brd-to-prd.md',
]
patterns = [
    r'单轮\s*≤\s*5',
    r'单轮\s*\[产品\]\s*问题\s*≤\s*5',
    r'等回答才写入',
    r'等回答才继续写',
    r'超过\s*5\s*个分批',
    r'等回答后再问下一批',
]
hits = []
for path in files:
    text = path.read_text(errors='ignore')
    for pattern in patterns:
        if re.search(pattern, text):
            hits.append(f'{path.relative_to(root)} -> {pattern}')
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

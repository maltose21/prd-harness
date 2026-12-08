#!/usr/bin/env bash
# Test: ground-check graph consistency dimension
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md"
VALIDATOR="$SCRIPT_DIR/hooks/validate-knowledge-graph.sh"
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

echo "=== Test Suite: ground-check graph consistency ==="

echo ""
echo "--- Deterministic graph validator ---"
check "graph validator exists" "test -f $VALIDATOR"
check "graph validator is executable" "test -x $VALIDATOR"
check "current graph passes deterministic validator" "$VALIDATOR | grep -q '知识图谱校验通过'"
check "validator success wording distinguishes mapped learned rules" "$VALIDATOR | grep -q '已映射学习规则引用' && ! $VALIDATOR | grep -q '学习规则引用 .*均一致'"
check "graph uses source business rule ids" "! grep -q 'BR-[A-Z]-[0-9][0-9][0-9]' '$SCRIPT_DIR/knowledge/_meta/graph.md'"
check "graph avoids stale dedupe/reconciliation labels" "! grep -Eq '幂等保障|对账键|IDEM' '$SCRIPT_DIR/knowledge/_meta/graph.md'"
check "validator rejects stale graph labels" "tmp=\$(mktemp -d); cp -R '$SCRIPT_DIR/knowledge' \"\$tmp/knowledge\"; python3 - \"\$tmp/knowledge/_meta/graph.md\" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
path.write_text(path.read_text().replace('重复触发保护', '幂等保障', 1))
PY
out=\$(REALPRD_ROOT=\"\$tmp\" '$VALIDATOR' 2>&1 || true); echo \"\$out\" | grep -q 'stale labels'"
check "validator rejects unknown business rule ids" "tmp=\$(mktemp -d); cp -R '$SCRIPT_DIR/knowledge' \"\$tmp/knowledge\"; printf '\n| X | G999 | invented |\n' >> \"\$tmp/knowledge/_meta/graph.md\"; out=\$(REALPRD_ROOT=\"\$tmp\" '$VALIDATOR' 2>&1 || true); echo \"\$out\" | grep -q 'unknown business rule ids' && echo \"\$out\" | grep -q 'G999'"
check "validator rejects unknown constitution ids" "tmp=\$(mktemp -d); cp -R '$SCRIPT_DIR/knowledge' \"\$tmp/knowledge\"; printf '\n| CONST-999 | G1 | invented |\n' >> \"\$tmp/knowledge/_meta/graph.md\"; out=\$(REALPRD_ROOT=\"\$tmp\" '$VALIDATOR' 2>&1 || true); echo \"\$out\" | grep -q 'unknown constitution ids' && echo \"\$out\" | grep -q 'CONST-999'"
check "validator rejects missing module mappings" "tmp=\$(mktemp -d); cp -R '$SCRIPT_DIR/knowledge' \"\$tmp/knowledge\"; python3 - \"\$tmp/knowledge/_meta/graph.md\" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
lines = [line for line in path.read_text().splitlines() if 'MOD-recharge' not in line]
text = '\n'.join(lines) + '\n'
if 'MOD-recharge' in text:
    raise SystemExit('fixture still contains MOD-recharge')
path.write_text(text)
PY
out=\$(REALPRD_ROOT=\"\$tmp\" '$VALIDATOR' 2>&1 || true); echo \"\$out\" | grep -q 'module ids missing' && echo \"\$out\" | grep -q 'MOD-recharge'"
check "validator reports unmapped learned rules without failing" "tmp=\$(mktemp -d); cp -R '$SCRIPT_DIR/knowledge' \"\$tmp/knowledge\"; cat >> \"\$tmp/knowledge/domain/learned-rules.md\" <<'MD'

### LR-999
- **规则**：测试新增学习规则。
- **置信度**：confirmed
- **来源**：测试夹具
MD
out=\$(REALPRD_ROOT=\"\$tmp\" '$VALIDATOR'); echo \"\$out\" | grep -q '知识图谱校验通过' && echo \"\$out\" | grep -q 'LR-999'"

echo ""
echo "--- New dimension exists ---"
check "has graph consistency heading" "grep -q '图谱一致性' $SKILL"
check "has Dangling Nodes check" "grep -q 'Dangling' $SKILL"
check "has Orphan Rules check" "grep -q 'Orphan' $SKILL"
check "has Learned Rule Mapping check" "grep -q 'Learned Rule Mapping' $SKILL && grep -q 'learned-rules.md 中存在但 graph.md 中未映射' $SKILL"
check "has Broken Code Links check" "grep -q 'Broken Code Links' $SKILL"
check "has Stale Mappings check" "grep -q 'Stale Mappings' $SKILL"
check "has Constitution Coverage check" "grep -q 'Constitution Coverage' $SKILL"

echo ""
echo "--- References correct files ---"
check "references graph.md" "grep -q '_meta/graph.md' $SKILL"
check "references deterministic graph validator" "grep -q 'validate-knowledge-graph.sh' $SKILL"
check "references business-rules.md" "grep -q 'business-rules.md' $SKILL"
check "references code-context directories" "grep -q 'code-context/' $SKILL"
check "references constitution.md" "grep -q 'constitution.md' $SKILL"
check "references index.md for staleness" "grep -q 'index.md' $SKILL"

echo ""
echo "--- Output template updated ---"
check "report template has graph section" "grep -q '图谱一致性' $SKILL"
check "report avoids stale fixed scoring" "grep -q '总体健康度' $SKILL && ! grep -q '7 个维度' $SKILL && ! grep -q '总体评分' $SKILL"

echo ""
echo "--- Severity levels correct ---"
check "Dangling Nodes is Error" "grep -A2 'Dangling Nodes' $SKILL | grep -q 'Error\|❌'"
check "Orphan Rules is Warning" "grep -A2 'Orphan Rules' $SKILL | grep -q 'Warning\|⚠️'"
check "Broken Code Links is Error" "grep -A2 'Broken Code Links' $SKILL | grep -q 'Error\|❌'"

echo ""
echo "--- ID vocabulary aligned with source files ---"
check "ground-check describes source rule ids" "grep -q 'G1/S1/R1/T1/Z1/M1' $SKILL"
check "relation-types marks BR prefix deprecated" "grep -q '历史业务规则前缀（已弃用' '$SCRIPT_DIR/knowledge/_meta/relation-types.yaml'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

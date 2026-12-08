#!/usr/bin/env bash
# Test suite for thinking factors and reality-grounding rule consistency.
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

echo "=== Test Suite: thinking factor rules ==="

REALITY="$SCRIPT_DIR/knowledge/process/reality-grounding.md"
FACTORS="$SCRIPT_DIR/knowledge/domain/thinking-factors.md"
WRITER="$SCRIPT_DIR/skills/card-prd-writer/SKILL.md"
REVIEWER="$SCRIPT_DIR/skills/card-prd-reviewer/SKILL.md"
EXTRACT="$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md"
DRAFT="$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md"
SPINES="$SCRIPT_DIR/knowledge/process/requirement-type-spines.md"
WRITER_CHECK="$SCRIPT_DIR/knowledge/process/writer-step-checklist.md"
THINK_EXTRACT="$SCRIPT_DIR/skills/card-prd-thinking-extractor/SKILL.md"
SHARING="$SCRIPT_DIR/docs/sharing-brd-to-prd.md"
QUALITY="$SCRIPT_DIR/knowledge/process/prd-quality-standard.md"
BUSINESS_RULES="$SCRIPT_DIR/knowledge/domain/business-rules.md"
CONSTITUTION="$SCRIPT_DIR/knowledge/domain/card-platform-constitution.md"
CROSS_MODULE="$SCRIPT_DIR/knowledge/domain/cross-module-rules.md"

check "reality grounding requires all code-source search" "grep -q '查全部代码来源' '$REALITY' && grep -q '新老架构' '$REALITY'"
check "thinking factors define E8 tamper/authorization" "grep -q '| E8 | 被篡改/越权 |' '$FACTORS'"
check "thinking factors summary includes E1-E8" "grep -q '异常类 E1-E8' '$FACTORS'"
check "thinking factors define financial-risk block" "grep -q '资损高危显式标记' '$FACTORS' && grep -q '对照基准' '$FACTORS' && grep -q '产品可定义的金额/权益出错场景' '$FACTORS'"
check "writer scans E1-E8" "grep -q 'E1-E8' '$WRITER' && grep -q 'E3-E8异常' '$WRITER'"
check "writer requires financial-risk block" "grep -q '资损高危块' '$WRITER' && grep -q '产品可定义出错场景' '$WRITER'"
check "reviewer scans E1-E8" "grep -q 'E1-E8' '$REVIEWER'"
check "extract pipeline scans E3-E8" "grep -q 'E3-E8异常' '$EXTRACT'"
check "extract pipeline uses business dedupe wording" "grep -q 'E6业务去重语义' '$EXTRACT' && ! grep -q 'E6幂等' '$EXTRACT'"
check "draft pipeline uses business dedupe wording" "grep -q '漏业务去重语义' '$DRAFT' && ! grep -q '漏幂等' '$DRAFT'"
check "public docs use business dedupe wording" "grep -q '消费写类查业务去重语义' '$SHARING' && grep -q '业务去重语义 + 抵扣顺序' '$SHARING' && ! grep -q '消费写类查有没有幂等键\|消费写类想到幂等键\|核心模式（状态机完整性、幂等键' '$SHARING'"
check "quality standard uses business dedupe wording" "grep -q '业务去重语义+抵扣顺序说明' '$QUALITY' && grep -q '消费写类缺业务去重语义' '$QUALITY' && ! grep -q '幂等+抵扣顺序说明\|消费写类缺幂等说明' '$QUALITY'"
check "draft loop treats round limit as diagnostic gate" "grep -q '三轮不是交付捷径' '$DRAFT' && grep -q '停在 draft，不标“可进入 Phase 3”' '$DRAFT' && ! grep -q '3轮后 L1 未通过 → 对剩余 fail 执行降级方案' '$DRAFT'"
check "quality standard forbids shortcut downgrades" "grep -q 'L0 阻断项不得降级' '$QUALITY' && grep -q '事实/架构错误不得降级' '$QUALITY' && grep -q '不得以当前层级交付' '$QUALITY' && ! grep -q '剩余发现转为 §7 待确认事项 | 以当前层级交付' '$QUALITY'"
check "quality standard requires owner on downgrade" "grep -q '可降级项必须有 owner' '$QUALITY' && grep -q '不能只写“待确认”' '$QUALITY'"
check "quality standard does not call L0 deliver-ready" "grep -q 'L0 — 底线通过' '$QUALITY' && grep -q '不进入 /deliver' '$QUALITY' && ! grep -q 'L0 — 可交付\|L0 是最低可交付' '$QUALITY'"
check "active thinking samples avoid idempotency-key product wording" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
targets = [root / 'docs' / 'prd-sources']
excluded_parts = {'validation', 'raw'}
patterns = [
    '幂等',
    'IDEM',
    '防重',
    '消费写类查有没有幂等键',
    '消费写类想到幂等键',
    '消费类漏幂等',
    '核心模式（状态机完整性、幂等键',
    '幂等键 + 抵扣顺序',
    '补幂等键',
    'IDEM 幂等键',
    '消费写类 → 幂等键',
    '缺幂等键',
    '幂等键缺失',
    '幂等三连缺',
    '零幂等',
    '必查幂等键',
    '幂等键必问',
    'E6 幂等键',
    '幂等防重',
    '幂等 E6',
    '消费写类必查幂等',
    '幂等/冲正',
    '幂等与防重',
    '幂等键与防重',
    '幂等键字段**未提',
    '幂等键是什么',
    'E6/E6',
    '业务去重口径归研发',
    '归研发实现',
    '字段归研发',
    '重复触发处理复',
    '重复触发处理发',
    'write-owner',
]
hits = []
for base in targets:
    for path in sorted(base.rglob('*.md')):
        rel_parts = set(path.relative_to(base).parts)
        if rel_parts & excluded_parts:
            continue
        text = path.read_text(errors='ignore')
        for pattern in patterns:
            if pattern in text:
                hits.append(f'{path.relative_to(root)} -> {pattern}')
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"
check "active process docs avoid old IDEM labels" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
paths = []
paths += sorted((root / 'commands').glob('*.md'))
paths += [path for path in sorted((root / 'skills').glob('*/SKILL.md')) if path.parent.name != 'card-language-compliance']
paths += sorted((root / 'knowledge' / 'process').glob('*.md'))
paths += sorted((root / 'knowledge' / 'templates').glob('*.md'))
paths += sorted((root / 'docs' / 'prd-sources').glob('*.md'))
patterns = ['IDEM', '幂等键', '技术防重复', '业务去重口径归研发', '归研发实现', 'write-owner']
hits = []
for path in paths:
    if 'validation' in path.parts or 'raw' in path.parts:
        continue
    text = path.read_text(errors='ignore')
    for pattern in patterns:
        if pattern in text:
            hits.append(f'{path.relative_to(root)} -> {pattern}')
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"
check "requirement spines scan E1-E8/E3-E8" "grep -q 'E1-E8' '$SPINES' && grep -q 'E3-E8' '$SPINES'"
check "requirement spines require financial-risk block" "grep -q '资损高危显式块' '$SPINES' && grep -q '产品可定义的金额/权益出错场景' '$SPINES'"
check "transfer variant uses business repeat wording" "grep -q '领取/撤回/退回的重复触发结果' '$SPINES' && grep -q '领取/撤回/退回的重复触发结果' '$SCRIPT_DIR/knowledge/process/thinking-model-checklist.md' && grep -q '领取/撤回/退回的重复触发结果' '$WRITER_CHECK' && grep -q '领取/撤回/退回的重复触发结果' '$THINK_EXTRACT' && grep -q '领取、撤回、退回的重复触发结果' '$REVIEWER' && ! grep -q 'claim/revoke\|claim-revoke' '$SPINES' '$SCRIPT_DIR/knowledge/process/thinking-model-checklist.md' '$WRITER_CHECK' '$THINK_EXTRACT' '$REVIEWER'"
check "writer checklist scans E1-E8" "grep -q 'E1-E8' '$WRITER_CHECK'"
check "thinking extractor examples use E1-E8" "grep -q 'E1-E8' '$THINK_EXTRACT'"
check "domain factors avoid implementation-dedupe wording" "grep -q '业务去重语义' '$FACTORS' && grep -q '具体技术去重标识和落地机制不写入 PRD' '$FACTORS' && grep -q '重复触发保护' '$BUSINESS_RULES' && ! grep -q '幂等 key\|handler幂等\|幂等实现\|幂等保障\|归研发实现' '$FACTORS' '$BUSINESS_RULES'"
check "constitution uses repeat-trigger wording" "grep -q '重复触发保护' '$CONSTITUTION' && grep -q '不得产生第二次资产变化' '$CONSTITUTION' && ! grep -q '幂等保障\|必须幂等' '$CONSTITUTION'"
check "cross-module rules use reconciliation business wording" "grep -q '对账口径/不一致处置/校验位置/对不齐终态' '$CROSS_MODULE' && ! grep -q '对账键' '$CROSS_MODULE'"

check "active exception-factor refs no longer say E1-E7/E3-E7" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
files = [
    root / 'skills' / 'card-prd-writer' / 'SKILL.md',
    root / 'skills' / 'card-prd-reviewer' / 'SKILL.md',
    root / 'skills' / 'card-extract-pipeline' / 'SKILL.md',
    root / 'skills' / 'card-prd-thinking-extractor' / 'SKILL.md',
    root / 'knowledge' / 'process' / 'writer-step-checklist.md',
    root / 'knowledge' / 'process' / 'requirement-type-spines.md',
    root / 'knowledge' / 'domain' / 'thinking-factors.md',
]
hits = []
for path in files:
    text = path.read_text(errors='ignore')
    if 'E1-E7' in text or 'E3-E7' in text or '异常类 E1-E7' in text:
        hits.append(str(path.relative_to(root)))
if hits:
    print('\n'.join(hits))
    raise SystemExit(1)
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

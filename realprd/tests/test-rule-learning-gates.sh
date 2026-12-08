#!/usr/bin/env bash
# Test: /learn and card-rule-learning write gates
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

echo "=== Test Suite: rule-learning write gates ==="

RULE_SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-rule-learning/SKILL.md"
LEARN_CMD="$SCRIPT_DIR/commands/learn.md"

echo ""
echo "--- PM confirmation gate ---"
check "learn command forbids silent writes" "grep -Fq '禁止静默写入' '$LEARN_CMD'"
check "rule-learning has PM choice step" "grep -Fq 'PM 选择 [全部写入] / [逐条确认] / [跳过]' '$RULE_SKILL'"
check "rejected rules are not written" "grep -Fq '被拒绝的规则不写入' '$RULE_SKILL'"

echo ""
echo "--- Cross-layer conflict hard gate ---"
check "conflict is marked for裁决" "grep -Fq '⚠️ [与core层冲突:需裁决]' '$RULE_SKILL'"
check "conflict forbids all writes before裁决" "grep -Fq '裁决前禁止写入任何知识文件' '$RULE_SKILL'"
check "conflict does not write product/core before裁决" "grep -Fq '不写 Product 层、不改 Core 层' '$RULE_SKILL'"
check "conflict does not write meta before裁决" "grep -Fq '不更新' '$RULE_SKILL' && grep -Fq 'knowledge/_meta/conflicts.md' '$RULE_SKILL'"
check "conflict offers core-as-current default" "grep -Fq '默认处理：以 Core 为当前事实' '$RULE_SKILL'"
check "conflict B only records pending conflict" "grep -Fq '只有 PM 明确选择 B' '$RULE_SKILL'"
check "conflict C requires dev confirmation" "grep -Fq '研发已确认/Core 过时' '$RULE_SKILL'"
check "learn command mirrors zero-write conflict gate" "grep -Fq '裁决前不写 Product/Core' '$LEARN_CMD'"
check "PRD interim corrections are candidates only" "grep -Fq '扫描只生成候选' '$LEARN_CMD' && grep -Fq '单份 PRD 中间产物里的业务事实纠错留在该 PRD' '$LEARN_CMD' && grep -Fq 'PRD 中间产物边界' '$RULE_SKILL' && grep -Fq '不是写库授权' '$RULE_SKILL' && grep -Fq '不得直接写入 Product/Domain' '$RULE_SKILL' && grep -Fq '评审通过且上线落地后走' '$RULE_SKILL'"

echo ""
echo "--- Index and graduation side effects ---"
check "index refresh only follows actual writes" "grep -Fq '仅对本次实际新增/修改的条目更新' '$LEARN_CMD' && grep -Fq '只有发生实际落库时' '$RULE_SKILL'"
check "conflict/meta records do not refresh module freshness" "grep -Fq 'knowledge/_meta/conflicts.md' '$RULE_SKILL' && grep -Fq '不刷新模块知识更新时间' '$RULE_SKILL'"
check "graduation only triggers for learned-rules writes" "grep -Fq '实际新增/修改' '$LEARN_CMD' && grep -Fq 'knowledge/domain/learned-rules.md' '$LEARN_CMD' && grep -Fq '只记录冲突/待同步' '$RULE_SKILL' && grep -Fq '不触发晋升检查' '$RULE_SKILL'"

echo ""
echo "--- Anti-regression phrasing ---"
check "old auto-write product wording removed" "! grep -Fq 'PM 纠正仍然写入 Product 层' '$RULE_SKILL'"
check "old auto-mark core wording removed" "! grep -Fq 'Core 层已标记待验证' '$RULE_SKILL'"
check "old already-written wording removed" "! grep -Fq 'PM 纠正已写入 Product 层' '$RULE_SKILL'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

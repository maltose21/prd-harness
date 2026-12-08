#!/usr/bin/env bash
# Test: /intake confirmation and Core-write boundaries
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

echo "=== Test Suite: intake gates ==="

INTAKE_SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-chat-intake/SKILL.md"
INTAKE_CMD="$SCRIPT_DIR/commands/intake.md"
PARSER_SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-chat-parser/SKILL.md"

echo ""
echo "--- User confirmation gate ---"
check "command forbids silent writes" "grep -Fq '禁止静默写入' '$INTAKE_CMD'"
check "skill requires user confirmation" "grep -Fq '每条知识必须经用户确认后才能写入' '$INTAKE_SKILL'"
check "parser keeps items in business language" "grep -Fq 'business language' '$PARSER_SKILL' && grep -Fq 'no code/technical implementation' '$PARSER_SKILL'"

echo ""
echo "--- Core write boundary ---"
check "technical content becomes core sync candidate" "grep -Fq 'Core 同步候选（不直接写 Core）' '$INTAKE_SKILL'"
check "dev code explanations do not write core" "grep -Fq '代码里是这样实现的' '$INTAKE_SKILL' && grep -Fq 'sync-core' '$INTAKE_SKILL' && grep -Fq '代码走读验证后才能入 Core' '$INTAKE_SKILL'"
check "technical facts are not intake core writes" "grep -Fq '不通过' '$INTAKE_SKILL' && grep -Fq 'intake' '$INTAKE_SKILL' && grep -Fq 'knowledge/core/' '$INTAKE_SKILL'"
check "summary reports core sync candidates" "grep -Fq 'Core 同步候选 — 1 条（未写入，建议 /sync-core 验证）' '$INTAKE_SKILL'"
check "command mirrors no chat-to-core boundary" "grep -Fq '不能直接反向生成' '$INTAKE_CMD' && grep -Fq 'Core 同步候选' '$INTAKE_CMD'"
check "index updates only confirmed written entries" "grep -Fq '用户确认且实际写入' '$INTAKE_CMD' && grep -Fq '已导入 Core' '$INTAKE_CMD' && grep -Fq '不得把 Core 新鲜度/来源状态标记为已更新' '$INTAKE_SKILL'"

echo ""
echo "--- Anti-regression phrasing ---"
check "old technical-to-core table route removed" "! grep -Fq '技术实现/代码逻辑/接口能力/状态机 | **Core 层**' '$INTAKE_SKILL'"
check "old dev-explains-code-to-core route removed" "! grep -Fq '对话中研发解释\"代码里是这样实现的\" → Core 层' '$INTAKE_SKILL'"
check "old technical-fact-to-core route removed" "! grep -Fq '技术事实 | → Core 层' '$INTAKE_SKILL'"
check "old core write summary removed" "! grep -Fq 'knowledge/core/recharge.md (Core层)' '$INTAKE_SKILL'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

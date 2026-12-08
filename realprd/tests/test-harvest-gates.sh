#!/usr/bin/env bash
# Test: /harvest final-state and Core-write boundaries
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

echo "=== Test Suite: harvest gates ==="

HARVEST_SKILL="$SCRIPT_DIR/skills/card-knowledge-harvest/SKILL.md"
HARVEST_CMD="$SCRIPT_DIR/commands/harvest.md"

echo ""
echo "--- Final PRD hard gate ---"
check "command asks for reviewed and launched confirmation" "grep -Fq '已通过评审、是最终确认版本，且需求已上线落地' '$HARVEST_CMD'"
check "skill rejects deliver-done as sufficient" "grep -Fq 'meta.status: phase-3-deliver-done' '$HARVEST_SKILL'"
check "skill rejects drafts and pending launch" "grep -Fq '不接受草稿、评审中版本、修改中版本、待上线计划' '$HARVEST_SKILL'"

echo ""
echo "--- Core write boundary ---"
check "skill says harvest does not generate core" "grep -Fq 'Harvest 不生成 Core 层' '$HARVEST_SKILL'"
check "code-analysis source is not core write route" "grep -Fq '[from:代码分析]' '$HARVEST_SKILL' && grep -Fq '不直接写入 Core' '$HARVEST_SKILL'"
check "technical implementation becomes core sync candidate" "grep -Fq '技术实现 → Core 同步候选' '$HARVEST_SKILL'"
check "phase 5 forbids direct core writes" "grep -Fq '不得从 PRD 直接写' '$HARVEST_SKILL' && grep -Fq 'knowledge/core/' '$HARVEST_SKILL'"
check "report includes core sync candidates" "grep -Fq 'Core 同步候选（如有）' '$HARVEST_SKILL'"
check "command mirrors product/domain-only boundary" "grep -Fq '只沉淀终版产品知识到 Product/Domain 层' '$HARVEST_CMD'"
check "index freshness only follows actual harvest writes" "grep -Fq '只有发生实际落库时' '$HARVEST_SKILL' && grep -Fq '不刷新知识新鲜度' '$HARVEST_SKILL' && grep -Fq '元数据边界' '$HARVEST_CMD'"
check "core candidates do not update graph mappings" "grep -Fq '仅在报告中列出' '$HARVEST_SKILL' && grep -Fq '不更新' '$HARVEST_SKILL' && grep -Fq 'knowledge/_meta/graph.md' '$HARVEST_SKILL'"

echo ""
echo "--- Anti-regression phrasing ---"
check "old code-analysis-to-core explanation removed" "! grep -Fq '源于代码走读/dev-docs 的技术事实' '$HARVEST_SKILL'"
check "old core write route explanation removed" "! grep -Fq '来源为代码分析/dev-docs 的技术事实' '$HARVEST_SKILL'"
check "old core layer marker removed" "! grep -Fq '[层:core]' '$HARVEST_SKILL'"
check "old graph update wording removed" "! grep -Fq '如有新的规则→代码映射，更新' '$HARVEST_SKILL'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

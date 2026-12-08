#!/usr/bin/env bash
# Test: /ask and /ground-check write boundaries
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

echo "=== Test Suite: ask/ground gates ==="

ASK_CMD="$SCRIPT_DIR/commands/ask.md"
GROUND_CMD="$SCRIPT_DIR/commands/ground-check.md"
GROUND_SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md"

echo ""
echo "--- Ask write boundary ---"
check "ask may record gaps only after confirmation" "grep -Fq '用户确认后才写入' '$ASK_CMD' && grep -Fq 'knowledge/_meta/gaps.md' '$ASK_CMD'"
check "ask routes new business knowledge to learn" "grep -Fq '提议用户运行' '$ASK_CMD' && grep -Fq '/learn' '$ASK_CMD' && grep -Fq '不直接写' '$ASK_CMD' && grep -Fq 'knowledge/product-facts/' '$ASK_CMD'"
check "ask routes core updates to sync-core" "grep -Fq 'Core 更新必须走' '$ASK_CMD' && grep -Fq '/sync-core' '$ASK_CMD'"
check "ask write permission is scoped to gaps" "grep -Fq 'Write' '$ASK_CMD' && grep -Fq '权限仅用于用户确认后的' '$ASK_CMD' && grep -Fq 'knowledge/_meta/gaps.md' '$ASK_CMD'"

echo ""
echo "--- Ground-check read-only boundary ---"
check "ground command has no Write/Edit tools" "! grep -Eq 'allowed-tools:.*(Write|Edit)' '$GROUND_CMD'"
check "ground command declares read-only boundary" "grep -Fq '只读边界' '$GROUND_CMD' && grep -Fq '不写任何知识库文件' '$GROUND_CMD'"
check "ground command reads owning skill before deterministic scripts" "grep -Fq '先读取维护手册' '$GROUND_CMD' && grep -Fq 'card-ground-check/SKILL.md' '$GROUND_CMD' && grep -Fq '命令层在 skill 指引下必跑脚本' '$GROUND_CMD' && grep -Fq 'hooks/check-knowledge-format.sh' '$GROUND_CMD' && grep -Fq 'hooks/check-knowledge-boundary.sh' '$GROUND_CMD' && grep -Fq 'hooks/validate-knowledge-graph.sh' '$GROUND_CMD' && grep -Fq 'hooks/check-knowledge-session.sh' '$GROUND_CMD'"
check "ground skill stays read-only when scripts are command-layer" "grep -Fq '必须先 invoke 本 skill' '$GROUND_SKILL' && grep -Fq '本 skill 自身保持只读' '$GROUND_SKILL' && grep -Fq '如果直接调用本 skill 且没有脚本输出' '$GROUND_SKILL' && grep -Fq '不得伪造已运行结果' '$GROUND_SKILL'"
check "ground skill declares report-only behavior" "grep -Fq '只做检查报告，不写知识库文件' '$GROUND_SKILL'"
check "ground routes fixes to owning commands" "grep -Fq 'Core 事实更新' '$GROUND_SKILL' && grep -Fq '/sync-core' '$GROUND_SKILL' && grep -Fq 'PM 确认规则' '$GROUND_SKILL' && grep -Fq '/learn' '$GROUND_SKILL' && grep -Fq '原始材料蒸馏' '$GROUND_SKILL' && grep -Fq '/distill' '$GROUND_SKILL'"
check "ground routes stale Product by evidence source" "grep -Fq 'Product 过期只能请 PM 复核，并按证据来源分流' '$GROUND_SKILL' && grep -Fq '原始材料走' '$GROUND_SKILL' && grep -Fq '/distill' '$GROUND_SKILL' && grep -Fq '只有终版 PRD 已评审通过且上线落地才走' '$GROUND_SKILL' && grep -Fq '/harvest' '$GROUND_SKILL'"
check "ground boundary scan routes by evidence source" "grep -Fq 'hooks/check-knowledge-boundary.sh' '$GROUND_SKILL' && grep -Fq '按证据来源走' '$GROUND_SKILL' && grep -Fq '/sync-core' '$GROUND_SKILL' && grep -Fq '/learn' '$GROUND_SKILL' && grep -Fq '/distill' '$GROUND_SKILL' && grep -Fq '/intake' '$GROUND_SKILL' && grep -Fq '只有终版 PRD 已评审通过且上线落地才走' '$GROUND_SKILL' && grep -Fq '/harvest' '$GROUND_SKILL' && ! grep -Fq '走 /sync-core、/learn、/harvest 或 /intake' '$GROUND_SKILL'"
check "ground harvest routing requires launch" "grep -Fq '终版 PRD 已评审通过且上线落地后回采' '$GROUND_SKILL' && grep -Fq '终版 PRD 已评审通过且上线落地后回采' '$GROUND_CMD'"
check "ground does not use Write/Edit internally" "grep -Fq '不在本 skill 内使用 Write/Edit 修改文件' '$GROUND_SKILL'"
check "ground report routes advisory types explicitly" "grep -Fq '告警分流（必须按类型给出）' '$GROUND_SKILL' && grep -Fq 'Product 规则缺来源' '$GROUND_SKILL' && grep -Fq '外部对话、会议纪要' '$GROUND_SKILL' && grep -Fq 'Core-Product 结论冲突' '$GROUND_SKILL'"
check "ground report routes product technical wording separately" "grep -Fq 'Product 层技术实现口径' '$GROUND_SKILL' && grep -Fq '重写为业务语言' '$GROUND_SKILL' && grep -Fq 'Core sync candidate' '$GROUND_SKILL'"
check "ground report routes stale command references separately" "grep -Fq '知识库陈旧命令引用' '$GROUND_SKILL' && grep -Fq '不得引导用户调用不存在的命令' '$GROUND_SKILL'"
check "ground report forbids metadata refresh without actual writes" "grep -Fq '仅当实际落库发生时才刷新对应索引/元数据' '$GROUND_SKILL'"

echo ""
echo "--- Anti-regression phrasing ---"
check "ask no longer says it writes knowledge directly" "! grep -Fq '提议写入知识库（需 PM 确认）' '$ASK_CMD'"
check "ground command avoids stale fixed dimension count" "! grep -Fq '7 个维度' '$GROUND_CMD' && grep -Fq '确定性脚本结果' '$GROUND_CMD'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

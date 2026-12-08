#!/usr/bin/env bash
# Test: /sync-core Core update gates and post-write validation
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

echo "=== Test Suite: sync-core gates ==="

SYNC_CMD="$SCRIPT_DIR/commands/sync-core.md"

echo ""
echo "--- Fetch freshness gate ---"
check "fetch failure does not silently use old snapshot" "grep -Fq '不静默用旧快照当最新' '$SYNC_CMD'"
check "fetch compares local head with remote tracking commit" "grep -Fq 'git fetch --prune' '$SYNC_CMD' && grep -Fq 'git rev-parse HEAD' '$SYNC_CMD' && grep -Fq 'git rev-parse @{u}' '$SYNC_CMD' && grep -Fq '避免只看本地' '$SYNC_CMD'"
check "fetch failure stops writes by default" "grep -Fq '默认停止写入流程' '$SYNC_CMD' && grep -Fq '不更新 Core、不更新 freshness' '$SYNC_CMD'"
check "temporary stale snapshot cannot be persisted" "grep -Fq '非最新快照分析报告' '$SYNC_CMD' && grep -Fq '不得落库' '$SYNC_CMD'"

echo ""
echo "--- User confirmation gate ---"
check "core writes require user confirmation" "grep -Fq '必须得到用户确认后才能写入 Core 层' '$SYNC_CMD'"
check "unconfirmed sync writes no knowledge files" "grep -Fq '用户未确认或无法判断' '$SYNC_CMD' && grep -Fq '不写任何知识库文件' '$SYNC_CMD'"
check "product layer is not modified" "grep -Fq '不修改 Product 层' '$SYNC_CMD'"

echo ""
echo "--- Metadata and validation gate ---"
check "freshness yaml is mandatory" "grep -Fq 'knowledge/_meta/freshness.yaml' '$SYNC_CMD' && grep -Fq '状态置' '$SYNC_CMD' && grep -Fq 'fresh' '$SYNC_CMD'"
check "judgment card invalidation is mandatory" "grep -Fq '判断卡失效扫描' '$SYNC_CMD' && grep -Fq '可能过时' '$SYNC_CMD'"
check "post-write format checker is mandatory" "grep -Fq 'hooks/check-knowledge-format.sh' '$SYNC_CMD' && grep -Fq 'Core 标题' '$SYNC_CMD' && grep -Fq '必须纳入报告' '$SYNC_CMD'"
check "post-write boundary checker is mandatory" "grep -Fq 'hooks/check-knowledge-boundary.sh' '$SYNC_CMD' && grep -Fq 'Core 混入 PM/Product 来源' '$SYNC_CMD' && grep -Fq '陈旧命令引用风险' '$SYNC_CMD' && grep -Fq '必须纳入报告' '$SYNC_CMD'"
check "post-write graph validator is mandatory" "grep -Fq 'hooks/validate-knowledge-graph.sh' '$SYNC_CMD'"
check "post-write session checker is mandatory" "grep -Fq 'hooks/check-knowledge-session.sh' '$SYNC_CMD'"
check "failed validation blocks success claim" "grep -Fq '不宣称同步成功' '$SYNC_CMD'"
check "advisory validation cannot be ignored" "grep -Fq 'advisory 扫描出现风险' '$SYNC_CMD' && grep -Fq '不得静默忽略' '$SYNC_CMD'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

#!/usr/bin/env bash
# Test: L0 Stop gate checks every recently touched PRD dir, not only global-newest.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-l0.sh"
TMP="$(mktemp -d)"
PRD_ROOT="$TMP/docs/prd"
OLD_DIR="$PRD_ROOT/PRD-L0-OLD/draft"
NEW_DIR="$PRD_ROOT/PRD-L0-NEW/draft"

cleanup() {
  rm -rf "$TMP"
}
trap cleanup EXIT
mkdir -p "$OLD_DIR" "$NEW_DIR"

cat > "$OLD_DIR/v1.md" <<'PRD'
## 0. 背景
## 0.5 维度分解
### 组合矩阵
| # | 组合 | 覆盖功能点 |
|---|------|------------|
| 1 | 单一场景 | §3.1 |
## 1. 目标
## 2. 范围
## 3. 功能需求
### 3.1 推档位
- 业务规则：调用 queryVirtualCard 查询卡信息。
## 4. 非功能需求
## 5. 验收标准
## 6. 数据与埋点
## 7. 待确认事项
## 8. 溯源记录
- §3.1 [from:core]
## 9. 知识库变更提议
## 10. 附录
PRD

cat > "$NEW_DIR/v1.md" <<'PRD'
## 0. 背景
## 0.5 维度分解
### 组合矩阵
| # | 组合 | 覆盖功能点 |
|---|------|------------|
| 1 | 单一场景 | §3.1 |
## 1. 目标
## 2. 范围
## 3. 功能需求
### 3.1 推档位
- 业务规则：按订单金额推荐卡面额。
## 4. 非功能需求
## 5. 验收标准
## 6. 数据与埋点
## 7. 待确认事项
## 8. 溯源记录
- §3.1 [from:core]
## 9. 知识库变更提议
## 10. 附录
PRD

# Make NEW the global-newest artifact; OLD must still be checked because it was
# also touched in the current session window.
touch "$OLD_DIR/v1.md"
sleep 1
touch "$NEW_DIR/v1.md"

set +e
out="$(PRD_L0_RECENT_MINUTES=5 PRD_L0_PRD_ROOT="$PRD_ROOT" bash "$HOOK" 2>&1)"
rc=$?
set -e

if [ "$rc" -eq 2 ] && echo "$out" | grep -q "PRD-L0-OLD" && echo "$out" | grep -q "queryVirtualCard"; then
  echo "PASS: non-newest PRD dir violation was caught"
  exit 0
fi

echo "FAIL: expected rc=2 with PRD-L0-OLD/queryVirtualCard, got rc=$rc"
echo "$out"
exit 1

#!/usr/bin/env bash
# Test: L0 gate 对 draft strip @reasoning（内含类名不 BLOCK）；
#       对 deliver 不 strip（泄漏的 @reasoning 类名仍 BLOCK，兜底保险）。
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-l0.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
# Fixtures MUST live under draft/ and deliver/ subdirs — l0.sh classifies KIND
# by path (*/deliver/* → deliver, else → draft). A flat final.md would be
# misclassified as draft and silently strip @reasoning, defeating case B.
mkdir -p "$TMP/draft" "$TMP/deliver"
fail=0

# --- Draft: 完整章节骨架 + @reasoning 内含类名 → L0 应放行 @reasoning 术语 ---
draft="$TMP/draft/v1.md"
cat > "$draft" <<'EOF'
## 0. BRD 充分性评估
## 0.5 维度分解
### 组合矩阵
| # | 组合 | 覆盖 |
| 1 | 3.1 | ✅ |
## 0.6 功能点蓝图
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求
### 3.1 结算页推档位
<!--@reasoning
decision: 决策类-选取型
alt-rejected: 直接提供既有信息—排除，因 queryVirtualCard 不下放
confidence: 高
-->
- 业务规则：按金额推档
## 4. 验收标准
## 5. 非功能需求
## 6. 待产研讨论
## 7. 待确认事项
## 8. 溯源记录
- 3.1 档位规则 [from:core]
## 9. 知识库变更提议
## 10. 迭代状态
EOF
PRD_L0_TARGET="$draft" bash "$HOOK"; rc=$?
if [ $rc -eq 0 ]; then echo "PASS A: draft @reasoning 内类名不 BLOCK"; else echo "FAIL A: 期望 0 得 $rc"; fail=1; fi

# --- Deliver: @reasoning 泄漏 + 内含类名 → L0 应 BLOCK（不 strip，兜底）---
# 断言必须精确到"因类名命中 L0-3 而 BLOCK"，不能只看 rc=2——否则缺章节等
# 无关原因也会 rc=2，变成假通过（本 fixture 章节故意补全，排除干扰）。
deliver="$TMP/deliver/final.md"
cat > "$deliver" <<'EOF'
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求
### 3.1 结算页推档位
<!-- @reasoning
alt-rejected: 直接提供既有信息—排除，因 queryVirtualCard 不下放
-->
- 业务规则：按金额推档
## 4. 验收标准
## 5. 非功能需求
## 6. 待确认事项
EOF
set +e
out="$(PRD_L0_TARGET="$deliver" bash "$HOOK" 2>&1)"; rc=$?
set -e
if [ $rc -eq 2 ] && echo "$out" | grep -q "queryVirtualCard"; then
  echo "PASS B: deliver 泄漏类名仍 BLOCK（L0-3 命中）"
else
  echo "FAIL B: 期望 rc=2 且因 queryVirtualCard 命中 L0-3，得 rc=$rc"; fail=1
fi

exit $fail

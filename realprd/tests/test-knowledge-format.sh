#!/usr/bin/env bash
# Test: advisory knowledge format scanner.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CHECKER="$SCRIPT_DIR/hooks/check-knowledge-format.sh"
TMP_DIR="$(mktemp -d)"
PASS=0
FAIL=0

cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT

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

echo "=== Test Suite: knowledge format ==="

mkdir -p "$TMP_DIR/clean/core/_aggregate" "$TMP_DIR/clean/modules" "$TMP_DIR/clean/product-facts" "$TMP_DIR/dirty/core" "$TMP_DIR/dirty/modules" "$TMP_DIR/dirty/product-facts/subdir"

cat > "$TMP_DIR/clean/core/global.md" <<'MD'
# Core 知识：卡中台全局

> 来源：代码仓库
> 最后更新：2026-08-16

## 系统定位
MD

cat > "$TMP_DIR/clean/core/recommendation.md" <<'MD'
# Core 知识：推荐域

> 来源：代码仓库
> 最后更新：2026-08-16

## 0. 模块概览
MD

cat > "$TMP_DIR/clean/core/_aggregate/call-chains.md" <<'MD'
# Core 横切聚合：调用链路

> 横切派生自 knowledge/core/ 模块 Core 文件。
> 最后更新：2026-08-16
MD

cat > "$TMP_DIR/clean/modules/global.md" <<'MD'
# 产品认知：卡中台

## 定位与边界
## 核心概念
## 不可违反原则
## 模块地图

| 模块 | slug | 职责 |
|------|------|------|
| 推荐域 | recommendation | 推档位 |

## 关键历史决策
MD

cat > "$TMP_DIR/clean/product-facts/recommendation.md" <<'MD'
# 模块认知：推荐域

## 模块概述
## 业务规则

1. 推档位必须区分 E 卡与购物卡。［来源：PM确认］

## 业务流程
## 上下游依赖
## 历史坑与已排除方案

- E 卡与购物卡不可混写。
- 模糊选优必须追问。

## 需求分析必确认维度
## 待定事项
MD

cat > "$TMP_DIR/dirty/core/recommendation.md" <<'MD'
# 推荐域

## 0. 模块概览
MD

cat > "$TMP_DIR/dirty/core/empty-source.md" <<'MD'
# Core 知识：空来源

> 来源：   
> 最后更新：2026-08-16

## 0. 模块概览
MD

cat > "$TMP_DIR/dirty/core/empty-updated.md" <<'MD'
# Core 知识：空更新时间

> 来源：代码仓库
> 最后更新：   
2026-08-16

## 0. 模块概览
MD

cat > "$TMP_DIR/dirty/modules/global.md" <<'MD'
# 产品认知：卡中台

## 定位与边界
## 核心概念
## 模块地图

| 模块 | slug | 职责 |
|------|------|------|
| 推荐域 | recommendation | 推档位 |
| 结算域 | settlement | 用卡 |
MD

cat > "$TMP_DIR/dirty/product-facts/recommendation.md" <<'MD'
# 推荐域

## 模块概述
## 业务规则

1. 推档位必须区分 E 卡与购物卡。
2. 空来源不应算有效来源。[来源:]

## 上下游依赖
## 历史坑与已排除方案

- E 卡与购物卡不可混写。

## 需求分析必确认维度
## 待定事项
MD

cat > "$TMP_DIR/dirty/product-facts/subdir/extra.md" <<'MD'
# 嵌套产品知识

## 业务规则

- 嵌套模块 bullet 规则缺少来源。
MD

echo ""
echo "--- Checker behavior ---"
check "checker exists" "test -x '$CHECKER'"
check "clean fixture reports no format risk" "'$CHECKER' '$TMP_DIR/clean' | grep -q '✅ 未发现'"
check "fullwidth source marker is accepted" "! '$CHECKER' '$TMP_DIR/clean' | grep -q 'Product 规则来源'"
check "dirty fixture reports core title risk" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'Core 标题格式'"
check "dirty fixture reports core metadata risk" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'Core 元数据'"
check "dirty fixture rejects empty core source" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'core/empty-source.md.*缺少可回溯来源'"
check "dirty fixture rejects cross-line core update date" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'core/empty-updated.md.*缺少 > 最后更新'"
check "dirty fixture reports product global section risk" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'Product 全局格式'"
check "dirty fixture reports product module title risk" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'Product 模块标题'"
check "dirty fixture reports missing business flow" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '业务流程'"
check "dirty fixture reports missing rule source" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'Product 规则来源'"
check "dirty fixture reports empty source marker" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '空来源不应算有效来源'"
check "dirty fixture reports bullet rule source gaps" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'bullet 规则缺少来源'"
check "dirty fixture scans nested product modules" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'product-facts/subdir/extra.md'"
check "dirty fixture reports declared missing core" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '缺少 core/settlement.md'"
check "dirty fixture reports summary counts" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '汇总：共' && '$CHECKER' '$TMP_DIR/dirty' | grep -q 'Product 规则来源'"
check "dirty fixture reports actionable routing" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '告警分流' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '/sync-core' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '按证据来源' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '终版 PRD 已评审通过且上线落地才走 /harvest'"
check "dirty fixture forbids invented product sources" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '不得编造来源'"
check "focused format limits findings to current module file" 'out=$(KNOWLEDGE_FORMAT_FOCUS="product-facts/recommendation.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 product-facts/recommendation.md"* && "$out" == *"空来源不应算有效来源"* && "$out" != *"product-facts/subdir/extra.md"* && "$out" != *"core/empty-source.md"* ]]'
check "focused format accepts knowledge-prefixed paths" 'out=$(KNOWLEDGE_FORMAT_FOCUS="knowledge/product-facts/subdir/extra.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 product-facts/subdir/extra.md"* && "$out" == *"嵌套模块 bullet 规则缺少来源"* && "$out" != *"空来源不应算有效来源"* ]]'
check "focused format accepts absolute paths" 'out=$(KNOWLEDGE_FORMAT_FOCUS="'$TMP_DIR/dirty/core/empty-source.md'" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 core/empty-source.md"* && "$out" == *"缺少可回溯来源"* && "$out" != *"product-facts/recommendation.md"* ]]'
check "focused format keeps related pairing only" 'out=$(KNOWLEDGE_FORMAT_FOCUS="product-facts/settlement.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 product-facts/settlement.md"* && "$out" == *"缺少 product-facts/settlement.md"* && "$out" == *"缺少 core/settlement.md"* && "$out" != *"空来源不应算有效来源"* ]]'
check "focused clean file reports no current-file format risk" 'out=$(KNOWLEDGE_FORMAT_FOCUS="product-facts/clean.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"✅ 未发现"* && "$out" == *"当前范围 product-facts/clean.md"* ]]'
check "dirty findings remain advisory exit 0" "'$CHECKER' '$TMP_DIR/dirty' >/dev/null"

echo ""
echo "--- Ground-check wiring ---"
check "ground-check references format scanner" "grep -q 'check-knowledge-format.sh' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check says format scanner is advisory" "grep -q '脚本只报告 advisory' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check report template includes format section" "grep -q '文件与格式规范' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md' && grep -q 'Product 规则来源' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check requires deterministic scan table" "grep -q '确定性扫描结果（必须纳入报告）' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md' && grep -q '不得只写“已检查”' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"

echo ""
echo "--- Active rule file ---"
check "knowledge-format rule points to current checkers" "grep -q 'check-knowledge-format.sh' '$SCRIPT_DIR/rules/knowledge-format.local.md' && grep -q 'check-knowledge-boundary.sh' '$SCRIPT_DIR/rules/knowledge-format.local.md'"
check "knowledge-format rule uses current Product source style" "grep -q 'Product 层业务规则.*\[来源:xxx\]' '$SCRIPT_DIR/rules/knowledge-format.local.md' && ! grep -q 'provenance block\|每条知识条目必须包含溯源块' '$SCRIPT_DIR/rules/knowledge-format.local.md'"
check "knowledge-format rule forbids Product technical wording" "grep -q 'Product 层不承载' '$SCRIPT_DIR/rules/knowledge-format.local.md' && grep -q 'DTO/VO/DO' '$SCRIPT_DIR/rules/knowledge-format.local.md' && grep -q 'camelCase/snake_case 技术字段' '$SCRIPT_DIR/rules/knowledge-format.local.md' && grep -q '幂等键、去重表、分布式锁' '$SCRIPT_DIR/rules/knowledge-format.local.md' && grep -q '对账口径' '$SCRIPT_DIR/rules/knowledge-format.local.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1

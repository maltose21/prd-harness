---
schema_version: 1
id: FINANCE-RULE-029
type: business-rule
title: 商品类型 × 库存模式
domain: finance
tags:
- 跨模块
- 商品类型 × 库存模式
- XM
- '2'
- 商品类型
- 库存模式
- 不同商品类型
- 实物
summary: XM-2 商品类型 × 库存模式 不同商品类型（实物/虚拟/权益/卡券）的库存模式可能不同（实物有实际库存、虚拟可能无限）。 - ⚠️ [需确认:产品] 各商品类型的库存校验规则是否一致？权益商品（fin-point-mall
  独有）走什么库存逻辑？ --- 二、兑换域 ↔ 积分支付域
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-2
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 55
  legacy_end_line: 62
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-2 商品类型 × 库存模式 不同商品类型（实物/虚拟/权益/卡券）的库存模式可能不同（实物有实际库存、虚拟可能无限）。 - ⚠️ [需确认:产品] 各商品类型的库存校验规则是否一致？权益商品（fin-point-mall
    独有）走什么库存逻辑？ --- 二、兑换域 ↔ 积分支付域
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商品类型 × 库存模式

## 定义
XM-2 商品类型 × 库存模式 不同商品类型（实物/虚拟/权益/卡券）的库存模式可能不同（实物有实际库存、虚拟可能无限）。 - ⚠️ [需确认:产品] 各商品类型的库存校验规则是否一致？权益商品（fin-point-mall 独有）走什么库存逻辑？ --- 二、兑换域 ↔ 积分支付域

## 结构
##### XM-2 商品类型 × 库存模式
不同商品类型（实物/虚拟/权益/卡券）的库存模式可能不同（实物有实际库存、虚拟可能无限）。
- ⚠️ [需确认:产品] 各商品类型的库存校验规则是否一致？权益商品（fin-point-mall 独有）走什么库存逻辑？

---

#### 二、兑换域 ↔ 积分支付域

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |

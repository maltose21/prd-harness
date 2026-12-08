---
schema_version: 1
id: SHOPDISPLAY-RULE-013
type: business-rule
title: shop-display · 13. 资产汇总查询（QueryGi…
domain: shop-display
tags:
- '13.'
- 资产汇总查询
- QueryGiftCardBaseInfoStrategy
- shop-display
- shop-display:13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）
summary: 13. 资产汇总查询（QueryGiftCardBaseInfoStrategy） [core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/127-155]
  区别于按卡 ID 详情：本接口返回购物卡的 数量+总余额聚合 （Property…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 353
  legacy_end_line: 362
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）
  conclusion: 13. 资产汇总查询（QueryGiftCardBaseInfoStrategy） [core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/127-155]
    区别于按卡 ID 详情：本接口返回购物卡的 数量+总余额聚合 （Property…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 13. 资产汇总查询（QueryGi…

## 定义
13. 资产汇总查询（QueryGiftCardBaseInfoStrategy） [core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/127-155] 区别于按卡 ID 详情：本接口返回购物卡的 数量+总余额聚合 （Property…

## 结构
#### 13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）

[core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/127-155]
> 区别于按卡 ID 详情：本接口返回购物卡的**数量+总余额聚合**（PropertyGroupVO），用于资产/钱包首页聚合展示，不返回单卡明细。
- 并发查三路（各 1000ms 超时）：礼品卡数量金额 `queryCardCountAndAmount`、红包余额 `getUsableBalance`、膨胀金数量金额 `queryExpansionMoneyAmountAndCount` [core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/138-144]
- 数量合并规则：礼品卡有数据算其 count；无超市卡但有红包时数量+1；膨胀金按可用数累加 [core:代码分析 QueryGiftCardBaseInfoStrategy.java buildPropertyWithResults/216-264]
- 聚合卡类型按 `cardTypeGroupMap` 把子类型余额合并到父类型 [core:代码分析 QueryGiftCardBaseInfoStrategy.java mergePropertyForGroup/165-192]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）` |

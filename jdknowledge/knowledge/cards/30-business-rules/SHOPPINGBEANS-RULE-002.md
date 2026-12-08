---
schema_version: 1
id: SHOPPINGBEANS-RULE-002
type: business-rule
title: Plus 会员订单返豆有专门计算逻辑
domain: shoppingbeans
tags:
- Plus 会员订单返豆有专门计算逻辑
- 购物返豆
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
- 实付扣减
summary: Plus 会员订单返豆有专门计算逻辑
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R001
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: OrderGreenCalcTaskServiceImpl.calcPointsPlusScore
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 业务规则要点
  conclusion: Plus 会员订单返豆有专门计算逻辑
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# Plus 会员订单返豆有专门计算逻辑

## 定义
Plus 会员订单返豆有专门计算逻辑

## 结构
- [admin.shoppingbeans.jd.local-R001] `OrderGreenCalcTaskServiceImpl.calcPointsPlusScore`：Plus 会员订单返豆有专门计算逻辑(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点` |

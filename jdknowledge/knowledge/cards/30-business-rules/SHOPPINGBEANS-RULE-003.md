---
schema_version: 1
id: SHOPPINGBEANS-RULE-003
type: business-rule
title: 黔货出山订单返豆与 Plus 分开计算
domain: shoppingbeans
tags:
- 黔货出山订单返豆与 Plus 分开计算
- 购物返豆
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
- 实付扣减
summary: 黔货出山订单返豆与 Plus 分开计算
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
  legacy_id: admin.shoppingbeans.jd.local-R002
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 黔货出山订单返豆与 Plus 分开计算
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 黔货出山订单返豆与 Plus 分开计算

## 定义
黔货出山订单返豆与 Plus 分开计算

## 结构
- [admin.shoppingbeans.jd.local-R002] `OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore`：黔货出山订单返豆与 Plus 分开计算(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点` |

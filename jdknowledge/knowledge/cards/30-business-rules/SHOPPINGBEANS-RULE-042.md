---
schema_version: 1
id: SHOPPINGBEANS-RULE-042
type: business-rule
title: admin.shoppingbeans.jd.local · co…
domain: shoppingbeans
tags:
- common-risks
- 易错点
- shoppingbeans
- admin.shoppingbeans.jd.local:common-risks#易错点
summary: 易错点 - RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore ：退款逆向必须同步台账，否则返豆与财务不一致。 - ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList
  ：订单发豆列…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:common-risks#易错点
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore ：退款逆向必须同步台账，否则返豆与财务不一致。 - ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList
    ：订单发豆列…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · co…

## 定义
易错点 - RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore ：退款逆向必须同步台账，否则返豆与财务不一致。 - ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList ：订单发豆列…

## 结构
#### 易错点

- `RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：退款逆向必须同步台账，否则返豆与财务不一致。
- `ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList`：订单发豆列表查询有参数校验，批量查询需控制入参。
- `OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore`：不同业务线计算不同，不能把 Plus 规则套到黔货出山。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md#易错点` |

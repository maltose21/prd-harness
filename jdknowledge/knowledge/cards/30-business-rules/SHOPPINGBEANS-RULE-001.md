---
schema_version: 1
id: SHOPPINGBEANS-RULE-001
type: business-rule
title: admin.shoppingbeans.jd.local · bu…
domain: shoppingbeans
tags:
- business-rules
- 业务规则要点
- shoppingbeans
- admin.shoppingbeans.jd.local:business-rules#业务规则要点
summary: 业务规则要点 - [admin.shoppingbeans.jd.local-R001] OrderGreenCalcTaskServiceImpl.calcPointsPlusScore ：Plus 会员订单返豆有专门计算逻辑(last
  verified:2026-11-02)。 - [admin.shopping…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [admin.shoppingbeans.jd.local-R001] OrderGreenCalcTaskServiceImpl.calcPointsPlusScore ：Plus 会员订单返豆有专门计算逻辑(last
    verified:2026-11-02)。 - [admin.shopping…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · bu…

## 定义
业务规则要点 - [admin.shoppingbeans.jd.local-R001] OrderGreenCalcTaskServiceImpl.calcPointsPlusScore ：Plus 会员订单返豆有专门计算逻辑(last verified:2026-11-02)。 - [admin.shopping…

## 结构
#### 业务规则要点

- [admin.shoppingbeans.jd.local-R001] `OrderGreenCalcTaskServiceImpl.calcPointsPlusScore`：Plus 会员订单返豆有专门计算逻辑(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R002] `OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore`：黔货出山订单返豆与 Plus 分开计算(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R003] `OrderAccountTaskWorkServiceImpl.saveOrderSendAccount`：订单维度发豆台账需保存，返豆需求要写订单维度追溯(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R004] `OrderGreenJpeasTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：Plus 返豆需写 ACF 台账(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R005] `RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：退款也需写 ACF 台账，逆向不是只扣回积分(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R006] `ShoppingBeansRpcServiceImpl.asyncQuerySkuBizPoints`：SKU 商业化积分信息可异步查询(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点` |

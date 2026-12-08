---
schema_version: 1
id: MALL-RULE-092
type: business-rule
title: point-shop-sep · common-risks · T…
domain: mall
tags:
- common-risks
- TRD-批次1-point-shop-sep
- mall
- point-shop-sep:common-risks#TRD-批次1-point-shop-sep
summary: '[TRD-批次1-point-shop-sep] - TRD-2026-H2-3：店铺迁移新架构时，余额查询、扣减和回滚任一能力缺失都会导致兑换链路不可闭环。 - TRD-2026-H2-15：手机号查询或透传涉及隐私授权，不能把手机号明文落在日志或无授权接口中。
  - TRD-2025-Q3-7：订单日志查询若只查同…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/common-risks.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep:common-risks#TRD-批次1-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/common-risks.md
  legacy_line: 16
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: point-shop-sep
  rule_type: section
  trigger: TRD-批次1-point-shop-sep
  conclusion: '[TRD-批次1-point-shop-sep] - TRD-2026-H2-3：店铺迁移新架构时，余额查询、扣减和回滚任一能力缺失都会导致兑换链路不可闭环。 - TRD-2026-H2-15：手机号查询或透传涉及隐私授权，不能把手机号明文落在日志或无授权接口中。
    - TRD-2025-Q3-7：订单日志查询若只查同…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · common-risks · T…

## 定义
[TRD-批次1-point-shop-sep] - TRD-2026-H2-3：店铺迁移新架构时，余额查询、扣减和回滚任一能力缺失都会导致兑换链路不可闭环。 - TRD-2026-H2-15：手机号查询或透传涉及隐私授权，不能把手机号明文落在日志或无授权接口中。 - TRD-2025-Q3-7：订单日志查询若只查同…

## 结构
#### [TRD-批次1-point-shop-sep]

- TRD-2026-H2-3：店铺迁移新架构时，余额查询、扣减和回滚任一能力缺失都会导致兑换链路不可闭环。
- TRD-2026-H2-15：手机号查询或透传涉及隐私授权，不能把手机号明文落在日志或无授权接口中。
- TRD-2025-Q3-7：订单日志查询若只查同步结果，会遗漏`exchangeOperateAsync`异步处理中状态。
- TRD-2025-Q4-积分商城异业迁移：供应商适配缺pointsType/site/tenantId/businessGroup会构造失败并抛业务异常。
- TRD-2025-Q4-兑换虚拟组套：虚拟组套需要上游明确拆分口径，否则通兑侧无法判断子商品积分扣减/回滚明细。
- TRD-2025-Q4-更新库存幂等：积分回滚方向和库存回滚方向容易混写，PRD需分清账户积分回滚与商城库存返还。
- TRD-2026-H1-1：京豆成本和促销成本写XML时，platform/department维度映射错误会影响结算口径。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/common-risks.md#TRD-批次1-point-shop-sep` |

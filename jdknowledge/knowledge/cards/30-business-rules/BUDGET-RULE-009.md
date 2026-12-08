---
schema_version: 1
id: BUDGET-RULE-009
type: business-rule
title: jingbean erp · business-rules · T…
domain: budget
tags:
- business-rules
- TRD-批次4-jingbean_erp
- budget
- jingbean_erp:business-rules#TRD-批次4-jingbean_erp
summary: '[TRD-批次4-jingbean erp] - [jingbean erp-R007] JingbeanServiceJsfImpl.createActivity ：创建预算活动时userErp、balance、type、businessName、beginDate、endDate、applyDate和部门字段均为…'
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/business-rules.md#TRD-批次4-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp:business-rules#TRD-批次4-jingbean_erp
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jingbean_erp
  rule_type: section
  trigger: TRD-批次4-jingbean_erp
  conclusion: '[TRD-批次4-jingbean erp] - [jingbean erp-R007] JingbeanServiceJsfImpl.createActivity ：创建预算活动时userErp、balance、type、businessName、beginDate、endDate、applyDate和部门字段均为…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · business-rules · T…

## 定义
[TRD-批次4-jingbean erp] - [jingbean erp-R007] JingbeanServiceJsfImpl.createActivity ：创建预算活动时userErp、balance、type、businessName、beginDate、endDate、applyDate和部门字段均为…

## 结构
#### [TRD-批次4-jingbean_erp]

- [jingbean_erp-R007] `JingbeanServiceJsfImpl.createActivity`：创建预算活动时userErp、balance、type、businessName、beginDate、endDate、applyDate和部门字段均为必填校验项，库存/订单类PRD不得弱化预算申请字段(来源:TRD-2026-H1-28-库存清单合并,代码已验证JingbeanServiceJsfImpl.createActivity,last_verified:2026-09-06)。
- [jingbean_erp-R008] `ActivityAlarmServiceImpl.sendEmail`：活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径(来源:TRD-2026-H1-28-库存清单合并,代码已验证ActivityAlarmServiceImpl.sendEmail,last_verified:2026-09-06)。
- [jingbean_erp-R009] TRD-2025-Q4-ERP订单迁移规则：订单完成、取消、退款、POP出库、自营出库、对账六类MQ是迁移对象；本目录仅保留业务描述未代码确认(last_verified:2026-09-06)。
- [jingbean_erp-R010] TRD-2025-Q4-ERP订单迁移规则：新老服务处理同一兑换单同类消息时需先抢占分布式锁，重试前先判断是否已到目标状态(来源:TRD-2025-Q4-ERP订单迁移MQ设计,业务描述未代码确认,last_verified:2026-09-06)。
- [jingbean_erp-R011] TRD-2025-Q4-ERP订单迁移规则：订单取消和退款需走兑换取消/SAGA链路，回滚积分时新增ERP订单类型(来源:TRD-2025-Q4-ERP订单迁移MQ设计,业务描述未代码确认,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/business-rules.md#TRD-批次4-jingbean_erp` |

---
schema_version: 1
id: FINANCE-RULE-123
type: business-rule
title: jingbean-core · common-risks · TR…
domain: finance
tags:
- common-risks
- TRD-批次3-jingbean-core
- finance
- jingbean-core:common-risks#TRD-批次3-jingbean-core
summary: '[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚：rollback先到、prepare后到会形成悬挂；必须通过 txId 级空回滚标记阻止后续扣豆继续发生。 - TRD-2026-H2-8-core回滚故障复盘：查询到扣减流水不等于扣豆事务已提交，隐藏/不可见流水需结合事务…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/common-risks.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:common-risks#TRD-批次3-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/common-risks.md
  legacy_line: 16
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次3-jingbean-core
  conclusion: '[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚：rollback先到、prepare后到会形成悬挂；必须通过 txId 级空回滚标记阻止后续扣豆继续发生。 - TRD-2026-H2-8-core回滚故障复盘：查询到扣减流水不等于扣豆事务已提交，隐藏/不可见流水需结合事务…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · common-risks · TR…

## 定义
[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚：rollback先到、prepare后到会形成悬挂；必须通过 txId 级空回滚标记阻止后续扣豆继续发生。 - TRD-2026-H2-8-core回滚故障复盘：查询到扣减流水不等于扣豆事务已提交，隐藏/不可见流水需结合事务…

## 结构
#### [TRD-批次3-jingbean-core]

- TRD-2026-H2-12-扣豆空回滚：rollback先到、prepare后到会形成悬挂；必须通过`txId`级空回滚标记阻止后续扣豆继续发生。
- TRD-2026-H2-8-core回滚故障复盘：查询到扣减流水不等于扣豆事务已提交，隐藏/不可见流水需结合事务状态判断，否则会误回滚或卡单。
- TRD-2026-H1-7-回滚接口新架构：新回滚方法属于资产类接口，错误码、超时、限流、调用量和灰度验证需要和调用方一起写入PRD。
- TRD-2025-Q4-扣负试算设计：扣负试算与正式扣减不能混用；试算通过后仍需说明正式扣减失败、重复请求和补偿路径(业务描述未代码确认)。
- TRD-2025-Q3-14-取消挽单验资：旧TRD提到的`JingbeanJsfServiceImpl.validateJingBeanAward`未在当前`jingbean-core`源码定位，若PRD复用该说法需先让研发确认。
- TRD-2026-H1-31-优惠券风控设计：领券风控若放在扣积分之后，失败会放大积分回滚积压和用户进线风险，需优先前置拦截。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/common-risks.md#TRD-批次3-jingbean-core` |

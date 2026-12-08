---
schema_version: 1
id: FINANCE-INT-054
type: integration
title: jingbean-core · responsibilities…（4）
domain: finance
tags:
- responsibilities
- TRD-批次3-jingbean-core
- finance
- jingbean-core:responsibilities#TRD-批次3-jingbean-core
summary: '[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚明确本仓负责TCC事务防悬挂：同一 txId 的prepare/rollback必须串行化处理。 - TRD-2026-H1-7-新架构接口设计明确本仓只承担回滚新架构下的试算/核心校验能力，营销豆回滚文案、统计索引治理不归本…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/responsibilities.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:responsibilities#TRD-批次3-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · responsibilities…（4）

## 定义
[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚明确本仓负责TCC事务防悬挂：同一 txId 的prepare/rollback必须串行化处理。 - TRD-2026-H1-7-新架构接口设计明确本仓只承担回滚新架构下的试算/核心校验能力，营销豆回滚文案、统计索引治理不归本…

## 结构
#### [TRD-批次3-jingbean-core]

- TRD-2026-H2-12-扣豆空回滚明确本仓负责TCC事务防悬挂：同一`txId`的prepare/rollback必须串行化处理。
- TRD-2026-H1-7-新架构接口设计明确本仓只承担回滚新架构下的试算/核心校验能力，营销豆回滚文案、统计索引治理不归本仓。
- TRD-2025-Q3-14-取消挽单验资明确本仓需要支持取消订单利益点校验，但旧文档中的`validateJingBeanAward`未在当前源码定位，不能写成已存在接口。
- TRD-2025-Q4-扣负试算设计明确扣负相关需求应描述试算、正式扣减、异常回滚三段边界，不能把试算通过等同于扣减成功(业务描述未代码确认)。
- TRD-2026-H1-31-优惠券风控设计明确优惠券风控失败应前置阻断消费链路，核心账本只承接通过风控后的扣减/回滚影响分析。
- TRD-2026-H2-17-白条券回收验资明确白条券取消验资属于取消前置条件；本仓仅记录对消费资金链路和回滚压力的风险边界。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/responsibilities.md#TRD-批次3-jingbean-core` |

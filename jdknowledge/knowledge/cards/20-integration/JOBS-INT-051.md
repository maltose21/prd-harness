---
schema_version: 1
id: JOBS-INT-051
type: integration
title: newsoa.jpos · responsibilities ·…（4）
domain: jobs
tags:
- responsibilities
- TRD-批次4-newsoa.jpos
- jobs
- newsoa.jpos:responsibilities#TRD-批次4-newsoa.jpos
summary: '[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06职责：newsoa承接activity cost belong成本归属模型，保障四级成本字段进入后端规则与数仓链路。 - TRD-2025-Q2-27职责：newsoa承接activity
  rules items规则明细持久化，保证重复pin…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/responsibilities.md#TRD-批次4-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:responsibilities#TRD-批次4-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newsoa.jpos
  upstream: newsoa.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · responsibilities ·…（4）

## 定义
[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06职责：newsoa承接activity cost belong成本归属模型，保障四级成本字段进入后端规则与数仓链路。 - TRD-2025-Q2-27职责：newsoa承接activity rules items规则明细持久化，保证重复pin…

## 结构
#### [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-06职责：newsoa承接activity_cost_belong成本归属模型，保障四级成本字段进入后端规则与数仓链路。
- TRD-2025-Q2-27职责：newsoa承接activity_rules_items规则明细持久化，保证重复pin聚合后仍能被worker逐条处理。
- TRD-2025-Q4职责：类目缓存同步需求在O域登记，PRD需显式标注运营后台与缓存任务执行方的职责边界。
- TRD-2026-H1-15职责：活动配置简化中，soa承担兑换转发、兑换次数限制查询、库存前置判断和取消兑换库存回滚判断。
- TRD-2026-H1-17职责：newsoa承担科技收款主体配置读取与生效，不承担项目管控MKT子任务页面展示。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/responsibilities.md#TRD-批次4-newsoa.jpos` |

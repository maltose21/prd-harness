---
schema_version: 1
id: JOBS-INT-043
type: integration
title: newsoa.jpos · capabilities · TRD-…
domain: jobs
tags:
- capabilities
- TRD-批次4-newsoa.jpos
- jobs
- newsoa.jpos:capabilities#TRD-批次4-newsoa.jpos
summary: '[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-03能力：运营后台依赖的类目接口需切换到新版本，旧类目接口下线前必须确认调用方影响。 - TRD-2025-Q1-06能力：豆池创建支持成本四级维度，并要求新代码/老数据、老代码/新数据兼容。
  - TRD-2025-Q2-27能力：DMS定向上传…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/capabilities.md#TRD-批次4-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:capabilities#TRD-批次4-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/capabilities.md
  legacy_line: 26
  legacy_end_line: 32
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

# newsoa.jpos · capabilities · TRD-…

## 定义
[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-03能力：运营后台依赖的类目接口需切换到新版本，旧类目接口下线前必须确认调用方影响。 - TRD-2025-Q1-06能力：豆池创建支持成本四级维度，并要求新代码/老数据、老代码/新数据兼容。 - TRD-2025-Q2-27能力：DMS定向上传…

## 结构
#### [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-03能力：运营后台依赖的类目接口需切换到新版本，旧类目接口下线前必须确认调用方影响。
- TRD-2025-Q1-06能力：豆池创建支持成本四级维度，并要求新代码/老数据、老代码/新数据兼容。
- TRD-2025-Q2-27能力：DMS定向上传可承接单文件重复用户，后端负责把重复明细转为可执行的发扣豆任务结构。
- TRD-2025-Q4能力：类目缓存同步由订阅任务驱动，newsoa侧PRD需标明与实际缓存执行仓的边界关系。
- TRD-2026-H1-17能力：科技主体配置化后，运营可通过DUCC变更主体，研发变更应聚焦配置校验与可观测性。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/capabilities.md#TRD-批次4-newsoa.jpos` |

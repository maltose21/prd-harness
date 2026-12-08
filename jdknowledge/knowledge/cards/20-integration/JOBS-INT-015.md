---
schema_version: 1
id: JOBS-INT-015
type: integration
title: jingbean-data-work · capabilities…（4）
domain: jobs
tags:
- capabilities
- TRD-批次5-jingbean-data-work
- jobs
- jingbean-data-work:capabilities#TRD-批次5-jingbean-data-work
summary: '[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13支持按domain归因统计业务费用，覆盖优惠券、京豆、红包、直降和现金类成本。 - TRD-2025-Q3-19 Spark3.4升级覆盖一批财经大数据任务，升级不应改变原统计口径。
  - TRD-其他-KSA支持沙特站点交易流水…'
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/capabilities.md#TRD-批次5-jingbean-data-work
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:capabilities#TRD-批次5-jingbean-data-work
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/capabilities.md
  legacy_line: 25
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-data-work
  upstream: jingbean-data-work
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · capabilities…（4）

## 定义
[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13支持按domain归因统计业务费用，覆盖优惠券、京豆、红包、直降和现金类成本。 - TRD-2025-Q3-19 Spark3.4升级覆盖一批财经大数据任务，升级不应改变原统计口径。 - TRD-其他-KSA支持沙特站点交易流水…

## 结构
#### [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13支持按domain归因统计业务费用，覆盖优惠券、京豆、红包、直降和现金类成本。
- TRD-2025-Q3-19 Spark3.4升级覆盖一批财经大数据任务，升级不应改变原统计口径。
- TRD-其他-KSA支持沙特站点交易流水和过期消息字段进入统一统计链路。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/capabilities.md#TRD-批次5-jingbean-data-work` |

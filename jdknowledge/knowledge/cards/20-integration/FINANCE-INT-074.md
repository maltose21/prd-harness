---
schema_version: 1
id: FINANCE-INT-074
type: integration
title: marketingbeans · responsibilities…（6）
domain: finance
tags:
- responsibilities
- TRD-批次5-marketingbeans
- finance
- marketingbeans:responsibilities#TRD-批次5-marketingbeans
summary: '[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送中marketingbeans负责台账侧BizLog接入、过期数量统计和新旧推送任务兼容。 - TRD-2025-Q1-10洗豆中marketingbeans负责承接普通豆/营销豆台账明细，不能把资产侧验资写成台账职责。
  - T…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/responsibilities.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:responsibilities#TRD-批次5-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/responsibilities.md
  legacy_line: 39
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · responsibilities…（6）

## 定义
[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送中marketingbeans负责台账侧BizLog接入、过期数量统计和新旧推送任务兼容。 - TRD-2025-Q1-10洗豆中marketingbeans负责承接普通豆/营销豆台账明细，不能把资产侧验资写成台账职责。 - T…

## 结构
#### [TRD-批次5-marketingbeans]

- TRD-2026-H1-16过期推送中marketingbeans负责台账侧BizLog接入、过期数量统计和新旧推送任务兼容。
- TRD-2025-Q1-10洗豆中marketingbeans负责承接普通豆/营销豆台账明细，不能把资产侧验资写成台账职责。
- TRD-2026-H2-4预警agent中marketingbeans/相关work负责提供豆池余额、活动阈值和日消耗统计给告警工作流。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/responsibilities.md#TRD-批次5-marketingbeans` |

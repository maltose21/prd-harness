---
schema_version: 1
id: FINANCE-INT-055
type: integration
title: jingbean-core · responsibilities…（5）
domain: finance
tags:
- responsibilities
- TRD-批次5-jingbean-core
- finance
- jingbean-core:responsibilities#TRD-批次5-jingbean-core
summary: '[TRD-批次5-jingbean-core] - TRD-2025-Q1-10 jingbean-core负责普通积分转京豆的最终账本交易，不承担资产侧活动验资。 - TRD-2026-H1-12 jingbean-core负责在退款到账延迟排障中判断积分回滚是否已执行、是否可重试和是否需人工补偿。
  - TRD-2…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/responsibilities.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:responsibilities#TRD-批次5-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/responsibilities.md
  legacy_line: 31
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · responsibilities…（5）

## 定义
[TRD-批次5-jingbean-core] - TRD-2025-Q1-10 jingbean-core负责普通积分转京豆的最终账本交易，不承担资产侧活动验资。 - TRD-2026-H1-12 jingbean-core负责在退款到账延迟排障中判断积分回滚是否已执行、是否可重试和是否需人工补偿。 - TRD-2…

## 结构
#### [TRD-批次5-jingbean-core]

- TRD-2025-Q1-10 jingbean-core负责普通积分转京豆的最终账本交易，不承担资产侧活动验资。
- TRD-2026-H1-12 jingbean-core负责在退款到账延迟排障中判断积分回滚是否已执行、是否可重试和是否需人工补偿。
- TRD-2025-Q2-35 jingbean-core涉及统计或账本更新时，应将死锁修复原则同步到相关DAO/服务层。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/responsibilities.md#TRD-批次5-jingbean-core` |

---
schema_version: 1
id: JOBS-INT-011
type: integration
title: jbeanAccount · responsibilities ·…（4）
domain: jobs
tags:
- responsibilities
- TRD-批次5-jbeanAccount
- jobs
- jbeanAccount:responsibilities#TRD-批次5-jbeanAccount
summary: '[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02 jbeanAccount负责过期账务批次、历史余额和扣减结果核对，不负责推送策略配置。 - TRD-2025-Q2-13 jbeanAccount负责把domain字段纳入收支统计口径，保证账务统计与大数据消费口径一致。
  - TRD-其他…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/responsibilities.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jbeanAccount:responsibilities#TRD-批次5-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jbeanAccount
  upstream: jbeanAccount
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · responsibilities ·…（4）

## 定义
[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02 jbeanAccount负责过期账务批次、历史余额和扣减结果核对，不负责推送策略配置。 - TRD-2025-Q2-13 jbeanAccount负责把domain字段纳入收支统计口径，保证账务统计与大数据消费口径一致。 - TRD-其他…

## 结构
#### [TRD-批次5-jbeanAccount]

- TRD-2025-Q1-02 jbeanAccount负责过期账务批次、历史余额和扣减结果核对，不负责推送策略配置。
- TRD-2025-Q2-13 jbeanAccount负责把domain字段纳入收支统计口径，保证账务统计与大数据消费口径一致。
- TRD-其他-KSA jbeanAccount负责对跨站点交易流水保留site、tenantId、pointsType、accountNo等账务归属字段。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/responsibilities.md#TRD-批次5-jbeanAccount` |

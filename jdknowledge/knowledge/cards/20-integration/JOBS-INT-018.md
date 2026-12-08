---
schema_version: 1
id: JOBS-INT-018
type: integration
title: jingbean-data-work · events · TRD…
domain: jobs
tags:
- events
- TRD-批次5-jingbean-data-work
- jobs
- jingbean-data-work:events#TRD-批次5-jingbean-data-work
summary: '[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13发/扣接口调用方需要把系统标识随流水事件传给统计链路。 - TRD-其他-KSA TransactionDetailTransform
  是交易流水Topic，承载pin、businessId、amount、callerId、si…'
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/events.md#TRD-批次5-jingbean-data-work
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:events#TRD-批次5-jingbean-data-work
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/events.md
  legacy_line: 14
  legacy_end_line: 18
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

# jingbean-data-work · events · TRD…

## 定义
[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13发/扣接口调用方需要把系统标识随流水事件传给统计链路。 - TRD-其他-KSA TransactionDetailTransform 是交易流水Topic，承载pin、businessId、amount、callerId、si…

## 结构
#### [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13发/扣接口调用方需要把系统标识随流水事件传给统计链路。
- TRD-其他-KSA`TransactionDetailTransform`是交易流水Topic，承载pin、businessId、amount、callerId、site和tenantId。
- TRD-其他-KSA`points_expire`是过期消息Topic，承载过期数量和预计过期时间，供统计与提醒联动。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/events.md#TRD-批次5-jingbean-data-work` |

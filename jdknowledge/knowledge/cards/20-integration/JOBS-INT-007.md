---
schema_version: 1
id: JOBS-INT-007
type: integration
title: jbeanAccount · events · TRD-批次5-j…
domain: jobs
tags:
- events
- TRD-批次5-jbeanAccount
- jobs
- jbeanAccount:events#TRD-批次5-jbeanAccount
summary: '[TRD-批次5-jbeanAccount] - TRD-其他-KSA TransactionDetailTransform 承载交易流水事件，金额字段需同时保留amount和marketingAmount。 - TRD-其他-KSA
  points expire 承载过期消息事件，消费者必须按pin+accountN…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/events.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jbeanAccount:events#TRD-批次5-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/events.md
  legacy_line: 13
  legacy_end_line: 17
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

# jbeanAccount · events · TRD-批次5-j…

## 定义
[TRD-批次5-jbeanAccount] - TRD-其他-KSA TransactionDetailTransform 承载交易流水事件，金额字段需同时保留amount和marketingAmount。 - TRD-其他-KSA points expire 承载过期消息事件，消费者必须按pin+accountN…

## 结构
#### [TRD-批次5-jbeanAccount]

- TRD-其他-KSA`TransactionDetailTransform`承载交易流水事件，金额字段需同时保留amount和marketingAmount。
- TRD-其他-KSA`points_expire`承载过期消息事件，消费者必须按pin+accountNumber+expireTime定位用户过期金额。
- TRD-2025-Q2-13月度/日度统计消息应带domain，用于下游大数据表和看板归因。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/events.md#TRD-批次5-jbeanAccount` |

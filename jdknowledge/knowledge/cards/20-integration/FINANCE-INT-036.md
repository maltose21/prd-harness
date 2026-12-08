---
schema_version: 1
id: FINANCE-INT-036
type: integration
title: jingbean-binlake · events · TRD-批…
domain: finance
tags:
- events
- TRD-批次5-jingbean-binlake
- finance
- jingbean-binlake:events#TRD-批次5-jingbean-binlake
summary: '[TRD-批次5-jingbean-binlake] - TRD-2025-Q2-7 PLUS过期通知事件链路为大数据计算、写入新表、binlake订阅、发MQ给PLUS监听。 - TRD-2025-Q3-21过期任务插入重复时应记录“任务已经存在，无需重复插入”，不应继续触发重试风暴。
  - TRD-其他-010发豆…'
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/events.md#TRD-批次5-jingbean-binlake
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:events#TRD-批次5-jingbean-binlake
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/events.md
  legacy_line: 15
  legacy_end_line: 19
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-binlake
  upstream: jingbean-binlake
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-binlake · events · TRD-批…

## 定义
[TRD-批次5-jingbean-binlake] - TRD-2025-Q2-7 PLUS过期通知事件链路为大数据计算、写入新表、binlake订阅、发MQ给PLUS监听。 - TRD-2025-Q3-21过期任务插入重复时应记录“任务已经存在，无需重复插入”，不应继续触发重试风暴。 - TRD-其他-010发豆…

## 结构
#### [TRD-批次5-jingbean-binlake]

- TRD-2025-Q2-7 PLUS过期通知事件链路为大数据计算、写入新表、binlake订阅、发MQ给PLUS监听。
- TRD-2025-Q3-21过期任务插入重复时应记录“任务已经存在，无需重复插入”，不应继续触发重试风暴。
- TRD-其他-010发豆/扣豆失败日志应独立写入指定category，供logbook或后续解析任务采集。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/events.md#TRD-批次5-jingbean-binlake` |

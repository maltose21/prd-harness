---
schema_version: 1
id: FINANCE-INT-033
type: integration
title: jingbean-binlake · capabilities ·…（5）
domain: finance
tags:
- capabilities
- TRD-批次5-jingbean-binlake
- finance
- jingbean-binlake:capabilities#TRD-批次5-jingbean-binlake
summary: '[TRD-批次5-jingbean-binlake] - TRD-2025-Q3-21 jingbean-binlake具备过期任务去重写入能力，避免同一pin同一年过期任务重复生成。 - TRD-2025-Q2-7 PLUS过期通知依赖binlake订阅大数据新表，将近30天过期营销豆结果转成MQ。
  - TRD-其…'
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/capabilities.md#TRD-批次5-jingbean-binlake
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:capabilities#TRD-批次5-jingbean-binlake
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/capabilities.md
  legacy_line: 32
  legacy_end_line: 36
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

# jingbean-binlake · capabilities ·…（5）

## 定义
[TRD-批次5-jingbean-binlake] - TRD-2025-Q3-21 jingbean-binlake具备过期任务去重写入能力，避免同一pin同一年过期任务重复生成。 - TRD-2025-Q2-7 PLUS过期通知依赖binlake订阅大数据新表，将近30天过期营销豆结果转成MQ。 - TRD-其…

## 结构
#### [TRD-批次5-jingbean-binlake]

- TRD-2025-Q3-21 jingbean-binlake具备过期任务去重写入能力，避免同一pin同一年过期任务重复生成。
- TRD-2025-Q2-7 PLUS过期通知依赖binlake订阅大数据新表，将近30天过期营销豆结果转成MQ。
- TRD-其他-010日志留痕要求失败发豆/扣豆调用可被独立采集，便于后续logbook平台消费。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/capabilities.md#TRD-批次5-jingbean-binlake` |

---
schema_version: 1
id: JOBS-INT-019
type: integration
title: jingbean-data-work · responsibili…
domain: jobs
tags:
- responsibilities
- 做什么
- jobs
- jingbean-data-work:responsibilities#做什么
summary: 做什么 - 消费京豆系统消息，统计用户收支、月度统计和用户维度汇总。 - 提供用户统计 RPC 保存/更新能力和回跑处理。 - 按消息类型过滤、构造统计实体并写入统计数据。
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-data-work
  upstream: jingbean-data-work
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · responsibili…

## 定义
做什么 - 消费京豆系统消息，统计用户收支、月度统计和用户维度汇总。 - 提供用户统计 RPC 保存/更新能力和回跑处理。 - 按消息类型过滤、构造统计实体并写入统计数据。

## 结构
#### 做什么

- 消费京豆系统消息，统计用户收支、月度统计和用户维度汇总。
- 提供用户统计 RPC 保存/更新能力和回跑处理。
- 按消息类型过滤、构造统计实体并写入统计数据。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/responsibilities.md#做什么` |

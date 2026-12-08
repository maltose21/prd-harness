---
schema_version: 1
id: JOBS-INT-013
type: integration
title: jingbean-data-work · capabilities…（2）
domain: jobs
tags:
- capabilities
- C1. 京豆收支统计消费
- jobs
- jingbean-data-work:capabilities#C1. 京豆收支统计消费
summary: C1. 京豆收支统计消费 - 业务说明：消费京豆流水消息，过滤后更新用户收支和月度统计。 - upstream： - 京豆系统消息/MQ - downstream： - 用户统计表 - 统计 RPC - 监控
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/capabilities.md#C1. 京豆收支统计消费
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:capabilities#C1. 京豆收支统计消费
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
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

# jingbean-data-work · capabilities…（2）

## 定义
C1. 京豆收支统计消费 - 业务说明：消费京豆流水消息，过滤后更新用户收支和月度统计。 - upstream： - 京豆系统消息/MQ - downstream： - 用户统计表 - 统计 RPC - 监控

## 结构
##### C1. 京豆收支统计消费

- 业务说明：消费京豆流水消息，过滤后更新用户收支和月度统计。
- upstream：
- 京豆系统消息/MQ
- downstream：
- 用户统计表
- 统计 RPC
- 监控

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/capabilities.md#C1. 京豆收支统计消费` |

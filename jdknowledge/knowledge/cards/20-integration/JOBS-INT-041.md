---
schema_version: 1
id: JOBS-INT-041
type: integration
title: newsoa.jpos · capabilities · C1.…
domain: jobs
tags:
- capabilities
- C1. 老 SOA 京豆发扣退服务
- jobs
- newsoa.jpos:capabilities#C1. 老 SOA 京豆发扣退服务
summary: C1. 老 SOA 京豆发扣退服务 - 业务说明：兼容老业务的京豆发放、扣除、强扣、回滚和过期查询。 - upstream： - 老 JPOS/RPC 调用方 - downstream： - jifen-soa - marketingbeans
  - points-expire - MQ 任务表
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/capabilities.md#C1. 老 SOA 京豆发扣退服务
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:capabilities#C1. 老 SOA 京豆发扣退服务
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  upstream: newsoa.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · capabilities · C1.…

## 定义
C1. 老 SOA 京豆发扣退服务 - 业务说明：兼容老业务的京豆发放、扣除、强扣、回滚和过期查询。 - upstream： - 老 JPOS/RPC 调用方 - downstream： - jifen-soa - marketingbeans - points-expire - MQ 任务表

## 结构
##### C1. 老 SOA 京豆发扣退服务

- 业务说明：兼容老业务的京豆发放、扣除、强扣、回滚和过期查询。
- upstream：
- 老 JPOS/RPC 调用方
- downstream：
- jifen-soa
- marketingbeans
- points-expire
- MQ 任务表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/capabilities.md#C1. 老 SOA 京豆发扣退服务` |

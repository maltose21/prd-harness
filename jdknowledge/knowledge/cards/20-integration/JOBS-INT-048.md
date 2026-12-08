---
schema_version: 1
id: JOBS-INT-048
type: integration
title: newsoa.jpos · responsibilities ·…
domain: jobs
tags:
- responsibilities
- 做什么
- jobs
- newsoa.jpos:responsibilities#做什么
summary: 做什么 - 提供老 SOA 侧京豆发放、扣除、强制消费、回滚和过期查询服务。 - 包含 JPOS job 任务基类、MQ 任务查询和活动规则服务。 - 向外暴露 RPC 服务，兼容老业务调用。
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# newsoa.jpos · responsibilities ·…

## 定义
做什么 - 提供老 SOA 侧京豆发放、扣除、强制消费、回滚和过期查询服务。 - 包含 JPOS job 任务基类、MQ 任务查询和活动规则服务。 - 向外暴露 RPC 服务，兼容老业务调用。

## 结构
#### 做什么

- 提供老 SOA 侧京豆发放、扣除、强制消费、回滚和过期查询服务。
- 包含 JPOS job 任务基类、MQ 任务查询和活动规则服务。
- 向外暴露 RPC 服务，兼容老业务调用。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/responsibilities.md#做什么` |

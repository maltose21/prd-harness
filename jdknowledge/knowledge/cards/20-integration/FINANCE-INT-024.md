---
schema_version: 1
id: FINANCE-INT-024
type: integration
title: jifen-soa · responsibilities · 做什么
domain: finance
tags:
- responsibilities
- 做什么
- finance
- jifen-soa:responsibilities#做什么
summary: 做什么 - 承接京豆账户、发放、扣减、强制扣减、回滚、余额/流水/过期查询等通用服务。 - 保留老 JPOS/JPeas 体系下的活动、豆池、过期、逆向、明细任务和告警处理。 - 通过 JSF/RPC、任务和消息链路为上层业务提供京豆能力门面。
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · responsibilities · 做什么

## 定义
做什么 - 承接京豆账户、发放、扣减、强制扣减、回滚、余额/流水/过期查询等通用服务。 - 保留老 JPOS/JPeas 体系下的活动、豆池、过期、逆向、明细任务和告警处理。 - 通过 JSF/RPC、任务和消息链路为上层业务提供京豆能力门面。

## 结构
#### 做什么

- 承接京豆账户、发放、扣减、强制扣减、回滚、余额/流水/过期查询等通用服务。
- 保留老 JPOS/JPeas 体系下的活动、豆池、过期、逆向、明细任务和告警处理。
- 通过 JSF/RPC、任务和消息链路为上层业务提供京豆能力门面。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/responsibilities.md#做什么` |

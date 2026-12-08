---
schema_version: 1
id: SEP-INT-006
type: integration
title: dispatchsvc · responsibilities ·…
domain: sep
tags:
- responsibilities
- 做什么
- sep
- dispatchsvc:responsibilities#做什么
summary: 做什么 - 运行活动规则状态、预警活动、营销豆冻结原交易码更新等调度任务。 - 消费 Bmall/兑鸥/京喜/青绿/伊藤等迁移消息，处理收入/消费豆迁移。 - 提供数据比对、动态 SQL 构造和迁移任务状态。
confidence: tentative
source_refs:
- applications/dispatchsvc/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: dispatchsvc:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/dispatchsvc/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: dispatchsvc
  upstream: dispatchsvc
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# dispatchsvc · responsibilities ·…

## 定义
做什么 - 运行活动规则状态、预警活动、营销豆冻结原交易码更新等调度任务。 - 消费 Bmall/兑鸥/京喜/青绿/伊藤等迁移消息，处理收入/消费豆迁移。 - 提供数据比对、动态 SQL 构造和迁移任务状态。

## 结构
#### 做什么

- 运行活动规则状态、预警活动、营销豆冻结原交易码更新等调度任务。
- 消费 Bmall/兑鸥/京喜/青绿/伊藤等迁移消息，处理收入/消费豆迁移。
- 提供数据比对、动态 SQL 构造和迁移任务状态。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/dispatchsvc/system_facts/responsibilities.md#做什么` |

---
schema_version: 1
id: MALL-INT-022
type: integration
title: point-shop-sep-score · responsibi…
domain: mall
tags:
- responsibilities
- 做什么
- mall
- point-shop-sep-score:responsibilities#做什么
summary: 做什么 - 提供积分发放、消费、回滚、积分渠道风控、场景配置、冻结和积分流水统计。 - 按业务类型处理消费回滚、收入回滚和计划名维度扣减。 - 通过 ES/DB 支持积分变化统计和用户/计划维度查询。
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep-score
  upstream: point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep-score · responsibi…

## 定义
做什么 - 提供积分发放、消费、回滚、积分渠道风控、场景配置、冻结和积分流水统计。 - 按业务类型处理消费回滚、收入回滚和计划名维度扣减。 - 通过 ES/DB 支持积分变化统计和用户/计划维度查询。

## 结构
#### 做什么

- 提供积分发放、消费、回滚、积分渠道风控、场景配置、冻结和积分流水统计。
- 按业务类型处理消费回滚、收入回滚和计划名维度扣减。
- 通过 ES/DB 支持积分变化统计和用户/计划维度查询。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/responsibilities.md#做什么` |

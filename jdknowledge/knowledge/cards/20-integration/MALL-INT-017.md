---
schema_version: 1
id: MALL-INT-017
type: integration
title: point-shop-sep-score · capabiliti…（2）
domain: mall
tags:
- capabilities
- C1. 积分统一操作与回滚
- mall
- point-shop-sep-score:capabilities#C1. 积分统一操作与回滚
summary: C1. 积分统一操作与回滚 - 业务说明：支撑积分发放、消费、消费回滚、收入回滚和按计划名回滚。 - upstream： - jd-sep - fin-point-mall - point-shop-sep 外部适配 - downstream：
  - 积分账户/流水库 - 风控规则 - ES 统计
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/capabilities.md#C1. 积分统一操作与回滚
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:capabilities#C1. 积分统一操作与回滚
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 18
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

# point-shop-sep-score · capabiliti…（2）

## 定义
C1. 积分统一操作与回滚 - 业务说明：支撑积分发放、消费、消费回滚、收入回滚和按计划名回滚。 - upstream： - jd-sep - fin-point-mall - point-shop-sep 外部适配 - downstream： - 积分账户/流水库 - 风控规则 - ES 统计

## 结构
##### C1. 积分统一操作与回滚

- 业务说明：支撑积分发放、消费、消费回滚、收入回滚和按计划名回滚。
- upstream：
- jd-sep
- fin-point-mall
- point-shop-sep 外部适配
- downstream：
- 积分账户/流水库
- 风控规则
- ES 统计

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/capabilities.md#C1. 积分统一操作与回滚` |

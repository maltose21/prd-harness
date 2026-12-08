---
schema_version: 1
id: MALL-INT-019
type: integration
title: point-shop-sep-score · capabiliti…（4）
domain: mall
tags:
- capabilities
- 能力地图候选
- mall
- point-shop-sep-score:capabilities#能力地图候选
summary: 能力地图候选 - capability name：积分发放/消费/回滚与风控 SaaS - primary repo： point-shop-sep-score - domain： mall - source facts： applications/point-shop-sep-score/system
  facts/…
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/capabilities.md
  legacy_line: 29
  legacy_end_line: 34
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

# point-shop-sep-score · capabiliti…（4）

## 定义
能力地图候选 - capability name：积分发放/消费/回滚与风控 SaaS - primary repo： point-shop-sep-score - domain： mall - source facts： applications/point-shop-sep-score/system facts/…

## 结构
#### 能力地图候选

- capability_name：积分发放/消费/回滚与风控 SaaS
- primary_repo：`point-shop-sep-score`
- domain：`mall`
- source_facts：`applications/point-shop-sep-score/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/capabilities.md#能力地图候选` |

---
schema_version: 1
id: MALL-INT-004
type: integration
title: fin-point-mall · capabilities · 能…
domain: mall
tags:
- capabilities
- 能力地图候选
- mall
- fin-point-mall:capabilities#能力地图候选
summary: 能力地图候选 - capability name：新积分商城兑换订单域 - primary repo： fin-point-mall - domain： mall - source facts： applications/fin-point-mall/system
  facts/responsibilities.md…
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/capabilities.md
  legacy_line: 27
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · capabilities · 能…

## 定义
能力地图候选 - capability name：新积分商城兑换订单域 - primary repo： fin-point-mall - domain： mall - source facts： applications/fin-point-mall/system facts/responsibilities.md…

## 结构
#### 能力地图候选

- capability_name：新积分商城兑换订单域
- primary_repo：`fin-point-mall`
- domain：`mall`
- source_facts：`applications/fin-point-mall/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/capabilities.md#能力地图候选` |

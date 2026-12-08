---
schema_version: 1
id: FINANCE-INT-042
type: integration
title: jingbean-core · capabilities · C1…
domain: finance
tags:
- capabilities
- C1. 京豆余额与账本查询
- finance
- jingbean-core:capabilities#C1. 京豆余额与账本查询
summary: C1. 京豆余额与账本查询 - 业务说明：对外提供用户京豆余额查询和基础账本响应。 - upstream： - jifen-soa - marketingbeans - point-shop-sep-score [需确认具体调用场景]
  - downstream： - MySQL/账本存储 - Redis/本地缓存
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/capabilities.md#C1. 京豆余额与账本查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:capabilities#C1. 京豆余额与账本查询
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · capabilities · C1…

## 定义
C1. 京豆余额与账本查询 - 业务说明：对外提供用户京豆余额查询和基础账本响应。 - upstream： - jifen-soa - marketingbeans - point-shop-sep-score [需确认具体调用场景] - downstream： - MySQL/账本存储 - Redis/本地缓存

## 结构
##### C1. 京豆余额与账本查询

- 业务说明：对外提供用户京豆余额查询和基础账本响应。
- upstream：
- jifen-soa
- marketingbeans
- point-shop-sep-score [需确认具体调用场景]
- downstream：
- MySQL/账本存储
- Redis/本地缓存

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/capabilities.md#C1. 京豆余额与账本查询` |

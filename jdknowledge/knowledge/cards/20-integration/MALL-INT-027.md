---
schema_version: 1
id: MALL-INT-027
type: integration
title: point-shop-sep · capabilities · C…（2）
domain: mall
tags:
- capabilities
- C2. 积分渠道和积分池管理
- mall
- point-shop-sep:capabilities#C2. 积分渠道和积分池管理
summary: C2. 积分渠道和积分池管理 - 业务说明：查询/管理积分渠道、积分池和用户积分余额流水。 - upstream： - 运营/外部 provider 调用 - downstream： - sep-score-market-core
  - MySQL/JSF
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/capabilities.md#C2. 积分渠道和积分池管理
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:capabilities#C2. 积分渠道和积分池管理
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · capabilities · C…（2）

## 定义
C2. 积分渠道和积分池管理 - 业务说明：查询/管理积分渠道、积分池和用户积分余额流水。 - upstream： - 运营/外部 provider 调用 - downstream： - sep-score-market-core - MySQL/JSF

## 结构
##### C2. 积分渠道和积分池管理

- 业务说明：查询/管理积分渠道、积分池和用户积分余额流水。
- upstream：
- 运营/外部 provider 调用
- downstream：
- sep-score-market-core
- MySQL/JSF

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/capabilities.md#C2. 积分渠道和积分池管理` |

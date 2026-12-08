---
schema_version: 1
id: MALL-INT-033
type: integration
title: point-shop-sep · responsibilities…
domain: mall
tags:
- responsibilities
- 做什么
- mall
- point-shop-sep:responsibilities#做什么
summary: 做什么 - 提供兑鸥/通兑外部接口、积分兑换操作、用户积分余额/流水查询和积分渠道/积分池管理。 - 通过 adapter 对接外部积分供应商和 sep-score 市场能力。 - 承接外部手机号查用户、积分兑换、回滚积分等能力。
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# point-shop-sep · responsibilities…

## 定义
做什么 - 提供兑鸥/通兑外部接口、积分兑换操作、用户积分余额/流水查询和积分渠道/积分池管理。 - 通过 adapter 对接外部积分供应商和 sep-score 市场能力。 - 承接外部手机号查用户、积分兑换、回滚积分等能力。

## 结构
#### 做什么

- 提供兑鸥/通兑外部接口、积分兑换操作、用户积分余额/流水查询和积分渠道/积分池管理。
- 通过 adapter 对接外部积分供应商和 sep-score 市场能力。
- 承接外部手机号查用户、积分兑换、回滚积分等能力。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/responsibilities.md#做什么` |

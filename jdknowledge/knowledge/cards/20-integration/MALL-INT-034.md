---
schema_version: 1
id: MALL-INT-034
type: integration
title: point-shop-sep · responsibilities…（2）
domain: mall
tags:
- responsibilities
- 不做什么
- mall
- point-shop-sep:responsibilities#不做什么
summary: 不做什么 - 不直接管理 fin-point-mall 新订单生命周期。 - 不作为京豆核心账本。 - 不负责 C 端页面渲染。
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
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

# point-shop-sep · responsibilities…（2）

## 定义
不做什么 - 不直接管理 fin-point-mall 新订单生命周期。 - 不作为京豆核心账本。 - 不负责 C 端页面渲染。

## 结构
#### 不做什么

- 不直接管理 fin-point-mall 新订单生命周期。
- 不作为京豆核心账本。
- 不负责 C 端页面渲染。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/responsibilities.md#不做什么` |

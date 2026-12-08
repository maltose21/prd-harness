---
schema_version: 1
id: MALL-INT-023
type: integration
title: point-shop-sep-score · responsibi…（2）
domain: mall
tags:
- responsibilities
- 不做什么
- mall
- point-shop-sep-score:responsibilities#不做什么
summary: 不做什么 - 不存京豆核心余额。 - 不负责兑换商品库存。 - 不负责 jd-sep 老订单页面。
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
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

# point-shop-sep-score · responsibi…（2）

## 定义
不做什么 - 不存京豆核心余额。 - 不负责兑换商品库存。 - 不负责 jd-sep 老订单页面。

## 结构
#### 不做什么

- 不存京豆核心余额。
- 不负责兑换商品库存。
- 不负责 jd-sep 老订单页面。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/responsibilities.md#不做什么` |

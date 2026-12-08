---
schema_version: 1
id: JOBS-INT-020
type: integration
title: jingbean-data-work · responsibili…（2）
domain: jobs
tags:
- responsibilities
- 不做什么
- jobs
- jingbean-data-work:responsibilities#不做什么
summary: 不做什么 - 不负责京豆真实余额扣减。 - 不负责活动配置。 - 不直接面向 C 端页面。
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-data-work
  upstream: jingbean-data-work
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · responsibili…（2）

## 定义
不做什么 - 不负责京豆真实余额扣减。 - 不负责活动配置。 - 不直接面向 C 端页面。

## 结构
#### 不做什么

- 不负责京豆真实余额扣减。
- 不负责活动配置。
- 不直接面向 C 端页面。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/responsibilities.md#不做什么` |

---
schema_version: 1
id: MALL-INT-013
type: integration
title: fin-point-mall · responsibilities…（2）
domain: mall
tags:
- responsibilities
- 不做什么
- mall
- fin-point-mall:responsibilities#不做什么
summary: 不做什么 - 不负责老 jd-sep 全量后台功能。 - 不直接维护外部会员积分余额。 - 不负责普通京豆核心账本。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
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

# fin-point-mall · responsibilities…（2）

## 定义
不做什么 - 不负责老 jd-sep 全量后台功能。 - 不直接维护外部会员积分余额。 - 不负责普通京豆核心账本。

## 结构
#### 不做什么

- 不负责老 jd-sep 全量后台功能。
- 不直接维护外部会员积分余额。
- 不负责普通京豆核心账本。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/responsibilities.md#不做什么` |

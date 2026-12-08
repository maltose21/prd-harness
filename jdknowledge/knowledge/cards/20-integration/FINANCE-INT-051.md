---
schema_version: 1
id: FINANCE-INT-051
type: integration
title: jingbean-core · responsibilities…
domain: finance
tags:
- responsibilities
- 做什么
- finance
- jingbean-core:responsibilities#做什么
summary: 做什么 - 提供京豆核心余额查询、积分兑换京豆、京豆抵扣规则计算与拆分能力。 - 维护活动、规则、用户 pin 规则、账户余额响应等核心对象。 - 作为多个上层仓的账本/规则底座，被 jifen-soa、marketingbeans、sep-score
  等调用。
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# jingbean-core · responsibilities…

## 定义
做什么 - 提供京豆核心余额查询、积分兑换京豆、京豆抵扣规则计算与拆分能力。 - 维护活动、规则、用户 pin 规则、账户余额响应等核心对象。 - 作为多个上层仓的账本/规则底座，被 jifen-soa、marketingbeans、sep-score 等调用。

## 结构
#### 做什么

- 提供京豆核心余额查询、积分兑换京豆、京豆抵扣规则计算与拆分能力。
- 维护活动、规则、用户 pin 规则、账户余额响应等核心对象。
- 作为多个上层仓的账本/规则底座，被 jifen-soa、marketingbeans、sep-score 等调用。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/responsibilities.md#做什么` |

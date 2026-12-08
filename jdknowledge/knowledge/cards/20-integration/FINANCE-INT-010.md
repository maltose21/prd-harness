---
schema_version: 1
id: FINANCE-INT-010
type: integration
title: bean-deduction-rule · responsibil…（2）
domain: finance
tags:
- responsibilities
- 不做什么
- finance
- bean-deduction-rule:responsibilities#不做什么
summary: 不做什么 - 不负责实际扣减京豆账本。 - 不负责订单支付履约。 - 不负责运营活动审批全流程。
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  upstream: bean-deduction-rule
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · responsibil…（2）

## 定义
不做什么 - 不负责实际扣减京豆账本。 - 不负责订单支付履约。 - 不负责运营活动审批全流程。

## 结构
#### 不做什么

- 不负责实际扣减京豆账本。
- 不负责订单支付履约。
- 不负责运营活动审批全流程。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/responsibilities.md#不做什么` |

---
schema_version: 1
id: FINANCE-INT-070
type: integration
title: marketingbeans · responsibilities…（2）
domain: finance
tags:
- responsibilities
- 不做什么
- finance
- marketingbeans:responsibilities#不做什么
summary: 不做什么 - 不承接普通京豆账本最终余额。 - 不负责积分商城兑换订单本身的下单/取消流程。 - 不把营销活动回滚风控当成通用京豆退款规则。
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · responsibilities…（2）

## 定义
不做什么 - 不承接普通京豆账本最终余额。 - 不负责积分商城兑换订单本身的下单/取消流程。 - 不把营销活动回滚风控当成通用京豆退款规则。

## 结构
#### 不做什么

- 不承接普通京豆账本最终余额。
- 不负责积分商城兑换订单本身的下单/取消流程。
- 不把营销活动回滚风控当成通用京豆退款规则。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/responsibilities.md#不做什么` |

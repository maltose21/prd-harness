---
schema_version: 1
id: FINANCE-INT-069
type: integration
title: marketingbeans · responsibilities…
domain: finance
tags:
- responsibilities
- 做什么
- finance
- marketingbeans:responsibilities#做什么
summary: 做什么 - 处理营销豆的消费、退款/退货回滚、过期、余额检查和异步任务。 - 维护营销豆交易明细、任务表、分表/影子表状态和用户余额缓存。 - 向外提供普通豆过期查询适配和营销豆逆向处理能力。
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# marketingbeans · responsibilities…

## 定义
做什么 - 处理营销豆的消费、退款/退货回滚、过期、余额检查和异步任务。 - 维护营销豆交易明细、任务表、分表/影子表状态和用户余额缓存。 - 向外提供普通豆过期查询适配和营销豆逆向处理能力。

## 结构
#### 做什么

- 处理营销豆的消费、退款/退货回滚、过期、余额检查和异步任务。
- 维护营销豆交易明细、任务表、分表/影子表状态和用户余额缓存。
- 向外提供普通豆过期查询适配和营销豆逆向处理能力。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/responsibilities.md#做什么` |

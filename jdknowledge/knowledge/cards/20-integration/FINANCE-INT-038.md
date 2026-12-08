---
schema_version: 1
id: FINANCE-INT-038
type: integration
title: jingbean-binlake · responsibiliti…（2）
domain: finance
tags:
- responsibilities
- 不做什么
- finance
- jingbean-binlake:responsibilities#不做什么
summary: 不做什么 - 不承接前台业务请求。 - 不定义京豆发放/扣减规则。 - 不替代核心账本，只做同步、缓存和消息补偿。
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-binlake
  upstream: jingbean-binlake
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-binlake · responsibiliti…（2）

## 定义
不做什么 - 不承接前台业务请求。 - 不定义京豆发放/扣减规则。 - 不替代核心账本，只做同步、缓存和消息补偿。

## 结构
#### 不做什么

- 不承接前台业务请求。
- 不定义京豆发放/扣减规则。
- 不替代核心账本，只做同步、缓存和消息补偿。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/responsibilities.md#不做什么` |

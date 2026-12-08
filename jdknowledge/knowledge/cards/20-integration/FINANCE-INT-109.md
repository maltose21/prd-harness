---
schema_version: 1
id: FINANCE-INT-109
type: integration
title: pop-bean · responsibilities · 不做什么
domain: finance
tags:
- responsibilities
- 不做什么
- finance
- pop-bean:responsibilities#不做什么
summary: 不做什么 - 不管理运营后台申请审批页面；后台在 pop-bean-man。 - 不负责用户普通京豆核心账本。 - 不负责积分商城兑换订单。
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean
  upstream: pop-bean
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · responsibilities · 不做什么

## 定义
不做什么 - 不管理运营后台申请审批页面；后台在 pop-bean-man。 - 不负责用户普通京豆核心账本。 - 不负责积分商城兑换订单。

## 结构
#### 不做什么

- 不管理运营后台申请审批页面；后台在 pop-bean-man。
- 不负责用户普通京豆核心账本。
- 不负责积分商城兑换订单。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/responsibilities.md#不做什么` |

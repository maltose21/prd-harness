---
schema_version: 1
id: BUDGET-INT-009
type: integration
title: jingbean erp · responsibilities ·…（2）
domain: budget
tags:
- responsibilities
- 不做什么
- budget
- jingbean_erp:responsibilities#不做什么
summary: 不做什么 - 不直接处理 C 端发豆扣豆。 - 不负责活动规则项的运营页面细节。 - 不作为积分商城兑换订单系统。
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean_erp
  upstream: jingbean_erp
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · responsibilities ·…（2）

## 定义
不做什么 - 不直接处理 C 端发豆扣豆。 - 不负责活动规则项的运营页面细节。 - 不作为积分商城兑换订单系统。

## 结构
#### 不做什么

- 不直接处理 C 端发豆扣豆。
- 不负责活动规则项的运营页面细节。
- 不作为积分商城兑换订单系统。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/responsibilities.md#不做什么` |

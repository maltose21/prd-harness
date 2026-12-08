---
schema_version: 1
id: BUDGET-INT-008
type: integration
title: jingbean erp · responsibilities ·…
domain: budget
tags:
- responsibilities
- 做什么
- budget
- jingbean_erp:responsibilities#做什么
summary: 做什么 - 提供活动创建、业务账户查询、调用方管理、业务授权和豆池余额缓存能力。 - 连接 HR/ERP 组织与财务账户信息，支撑京豆预算/账户管理。 - 发送豆池比对消息并提供余额缓存增减查询校验。
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# jingbean erp · responsibilities ·…

## 定义
做什么 - 提供活动创建、业务账户查询、调用方管理、业务授权和豆池余额缓存能力。 - 连接 HR/ERP 组织与财务账户信息，支撑京豆预算/账户管理。 - 发送豆池比对消息并提供余额缓存增减查询校验。

## 结构
#### 做什么

- 提供活动创建、业务账户查询、调用方管理、业务授权和豆池余额缓存能力。
- 连接 HR/ERP 组织与财务账户信息，支撑京豆预算/账户管理。
- 发送豆池比对消息并提供余额缓存增减查询校验。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/responsibilities.md#做什么` |

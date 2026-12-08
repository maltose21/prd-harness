---
schema_version: 1
id: BUDGET-INT-002
type: integration
title: jingbean erp · capabilities · C1.…
domain: budget
tags:
- capabilities
- C1. 京豆预算账户和豆池管理
- budget
- jingbean_erp:capabilities#C1. 京豆预算账户和豆池管理
summary: C1. 京豆预算账户和豆池管理 - 业务说明：创建活动、查询业务账户、维护调用方业务关系并触发豆池余额比对。 - upstream： - 运营/财务后台 - newadmin.jpos - downstream： - HR/ERP
  服务 - 豆池余额缓存 - 消息比对链路
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/capabilities.md#C1. 京豆预算账户和豆池管理
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:capabilities#C1. 京豆预算账户和豆池管理
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 18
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

# jingbean erp · capabilities · C1.…

## 定义
C1. 京豆预算账户和豆池管理 - 业务说明：创建活动、查询业务账户、维护调用方业务关系并触发豆池余额比对。 - upstream： - 运营/财务后台 - newadmin.jpos - downstream： - HR/ERP 服务 - 豆池余额缓存 - 消息比对链路

## 结构
##### C1. 京豆预算账户和豆池管理

- 业务说明：创建活动、查询业务账户、维护调用方业务关系并触发豆池余额比对。
- upstream：
- 运营/财务后台
- newadmin.jpos
- downstream：
- HR/ERP 服务
- 豆池余额缓存
- 消息比对链路

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/capabilities.md#C1. 京豆预算账户和豆池管理` |

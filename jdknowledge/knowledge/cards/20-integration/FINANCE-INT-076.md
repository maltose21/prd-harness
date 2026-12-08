---
schema_version: 1
id: FINANCE-INT-076
type: integration
title: newadmin.jpos · capabilities · C1…
domain: finance
tags:
- capabilities
- C1. 京豆活动与规则运营后台
- finance
- newadmin.jpos:capabilities#C1. 京豆活动与规则运营后台
summary: C1. 京豆活动与规则运营后台 - 业务说明：后台维护京豆活动、订单活动、规则项、过期规则和配置参数。 - upstream： - 运营后台用户 - downstream： - jifen-soa 活动/规则服务 - jingbean
  erp 财务同步
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/capabilities.md#C1. 京豆活动与规则运营后台
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:capabilities#C1. 京豆活动与规则运营后台
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 15
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  upstream: newadmin.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · capabilities · C1…

## 定义
C1. 京豆活动与规则运营后台 - 业务说明：后台维护京豆活动、订单活动、规则项、过期规则和配置参数。 - upstream： - 运营后台用户 - downstream： - jifen-soa 活动/规则服务 - jingbean erp 财务同步

## 结构
##### C1. 京豆活动与规则运营后台

- 业务说明：后台维护京豆活动、订单活动、规则项、过期规则和配置参数。
- upstream：
- 运营后台用户
- downstream：
- jifen-soa 活动/规则服务
- jingbean_erp 财务同步

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/capabilities.md#C1. 京豆活动与规则运营后台` |

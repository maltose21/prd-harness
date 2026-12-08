---
schema_version: 1
id: FINANCE-INT-084
type: integration
title: newadmin.jpos · responsibilities…
domain: finance
tags:
- responsibilities
- 做什么
- finance
- newadmin.jpos:responsibilities#做什么
summary: 做什么 - 提供京豆运营后台活动创建、订单活动、规则项、过期规则、推送配置和告警阈值维护。 - 支持活动申请人信息同步财务、配置参数编辑、过期短信/Push 配置校验。 - 管理地区/商品分类规则项和活动状态。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# newadmin.jpos · responsibilities…

## 定义
做什么 - 提供京豆运营后台活动创建、订单活动、规则项、过期规则、推送配置和告警阈值维护。 - 支持活动申请人信息同步财务、配置参数编辑、过期短信/Push 配置校验。 - 管理地区/商品分类规则项和活动状态。

## 结构
#### 做什么

- 提供京豆运营后台活动创建、订单活动、规则项、过期规则、推送配置和告警阈值维护。
- 支持活动申请人信息同步财务、配置参数编辑、过期短信/Push 配置校验。
- 管理地区/商品分类规则项和活动状态。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/responsibilities.md#做什么` |

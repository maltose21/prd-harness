---
schema_version: 1
id: FINANCE-INT-101
type: integration
title: pop-bean · capabilities · C1. POP…
domain: finance
tags:
- capabilities
- C1. POP 商家京豆消费网关
- finance
- pop-bean:capabilities#C1. POP 商家京豆消费网关
summary: C1. POP 商家京豆消费网关 - 业务说明：承接 POP 业务发豆/消费/回收计划和商家账户处理。 - upstream： - POP 商家营销业务 - pop-bean-man 管理配置 - downstream： -
  jifen-soa 京豆服务 - JMQ 消息 - MySQL/任务表
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/capabilities.md#C1. POP 商家京豆消费网关
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean:capabilities#C1. POP 商家京豆消费网关
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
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

# pop-bean · capabilities · C1. POP…

## 定义
C1. POP 商家京豆消费网关 - 业务说明：承接 POP 业务发豆/消费/回收计划和商家账户处理。 - upstream： - POP 商家营销业务 - pop-bean-man 管理配置 - downstream： - jifen-soa 京豆服务 - JMQ 消息 - MySQL/任务表

## 结构
##### C1. POP 商家京豆消费网关

- 业务说明：承接 POP 业务发豆/消费/回收计划和商家账户处理。
- upstream：
- POP 商家营销业务
- pop-bean-man 管理配置
- downstream：
- jifen-soa 京豆服务
- JMQ 消息
- MySQL/任务表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/capabilities.md#C1. POP 商家京豆消费网关` |

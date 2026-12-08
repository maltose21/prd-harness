---
schema_version: 1
id: FINANCE-INT-015
type: integration
title: jifen-soa · capabilities · C2. 京豆…
domain: finance
tags:
- capabilities
- C2. 京豆逆向和过期查询
- finance
- jifen-soa:capabilities#C2. 京豆逆向和过期查询
summary: C2. 京豆逆向和过期查询 - 业务说明：围绕订单逆向、过期普通豆/营销豆查询与提醒提供服务。 - upstream： - 退款/售后/过期提醒业务调用方 - downstream： - points-expire - marketingbeans
  - JMQ/Redis/HBase/MySQL
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/capabilities.md#C2. 京豆逆向和过期查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:capabilities#C2. 京豆逆向和过期查询
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/capabilities.md
  legacy_line: 19
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · capabilities · C2. 京豆…

## 定义
C2. 京豆逆向和过期查询 - 业务说明：围绕订单逆向、过期普通豆/营销豆查询与提醒提供服务。 - upstream： - 退款/售后/过期提醒业务调用方 - downstream： - points-expire - marketingbeans - JMQ/Redis/HBase/MySQL

## 结构
##### C2. 京豆逆向和过期查询

- 业务说明：围绕订单逆向、过期普通豆/营销豆查询与提醒提供服务。
- upstream：
- 退款/售后/过期提醒业务调用方
- downstream：
- points-expire
- marketingbeans
- JMQ/Redis/HBase/MySQL

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/capabilities.md#C2. 京豆逆向和过期查询` |

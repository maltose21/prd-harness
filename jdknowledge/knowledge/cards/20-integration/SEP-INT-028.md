---
schema_version: 1
id: SEP-INT-028
type: integration
title: jposMiddleware · capabilities · C…
domain: sep
tags:
- capabilities
- C1. 京豆规则与过期中间层适配
- sep
- jposMiddleware:capabilities#C1. 京豆规则与过期中间层适配
summary: C1. 京豆规则与过期中间层适配 - 业务说明：为上层系统统一查询抵扣渠道/规则、普通豆过期数和订单逆向可退豆量。 - upstream： - 积分商城/老 JPOS 调用方 - downstream： - bean-deduction-rule
  - points-expire - jifen-soa
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/capabilities.md#C1. 京豆规则与过期中间层适配
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jposMiddleware:capabilities#C1. 京豆规则与过期中间层适配
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jposMiddleware
  upstream: jposMiddleware
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · capabilities · C…

## 定义
C1. 京豆规则与过期中间层适配 - 业务说明：为上层系统统一查询抵扣渠道/规则、普通豆过期数和订单逆向可退豆量。 - upstream： - 积分商城/老 JPOS 调用方 - downstream： - bean-deduction-rule - points-expire - jifen-soa

## 结构
##### C1. 京豆规则与过期中间层适配

- 业务说明：为上层系统统一查询抵扣渠道/规则、普通豆过期数和订单逆向可退豆量。
- upstream：
- 积分商城/老 JPOS 调用方
- downstream：
- bean-deduction-rule
- points-expire
- jifen-soa

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/capabilities.md#C1. 京豆规则与过期中间层适配` |

---
schema_version: 1
id: FINANCE-GLS-013
type: glossary
title: OrderRelation父单
domain: finance
tags:
- OrderRelation父单
- finance
- OrderRelation.PARENT
- jifen-soa-E009
summary: '1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#状态/枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 180
version: 1
related: []
fields:
  legacy_id: jifen-soa-E009
  legacy_type: enum
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 14
  legacy_end_line: 14
  last_verified_basis: legacy_last_verified
  code_anchor: OrderRelation.PARENT
  source: code
  repo: jifen-soa
  term: OrderRelation父单
  scope: finance
  primary_field: OrderRelation.PARENT
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# OrderRelation父单

## 定义
- OrderStatus: [E001]1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订单, [E007]8=微信订单；OrderRelation: [E008]0=子单, [E009]1=父单 (last_verified:2026-11-02)。

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | OrderRelation父单 |
| scope | finance |
| primary_field | `OrderRelation.PARENT` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#状态/枚举` |

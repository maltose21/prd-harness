---
schema_version: 1
id: FINANCE-GLS-015
type: glossary
title: ExchangeJpeasStatus兑换成功
domain: finance
tags:
- ExchangeJpeasStatus兑换成功
- finance
- ExchangeJpeasStatus.JPEAS_SUCCESS
- jifen-soa-E011
summary: 0=PENDING, [E011]1=JPEAS SUCCESS, [E012]-1=FAILURE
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
  legacy_id: jifen-soa-E011
  legacy_type: enum
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 15
  legacy_end_line: 15
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeJpeasStatus.JPEAS_SUCCESS
  source: code
  repo: jifen-soa
  term: ExchangeJpeasStatus兑换成功
  scope: finance
  primary_field: ExchangeJpeasStatus.JPEAS_SUCCESS
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# ExchangeJpeasStatus兑换成功

## 定义
- ExchangeJpeasStatus: [E010]0=PENDING, [E011]1=JPEAS_SUCCESS, [E012]-1=FAILURE (last_verified:2026-11-02)。

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | ExchangeJpeasStatus兑换成功 |
| scope | finance |
| primary_field | `ExchangeJpeasStatus.JPEAS SUCCESS` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#状态/枚举` |

---
schema_version: 1
id: FINANCE-GLS-014
type: glossary
title: ExchangeJpeasStatus待处理
domain: finance
tags:
- ExchangeJpeasStatus待处理
- finance
- ExchangeJpeasStatus.PENDING
- jifen-soa-E010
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
  legacy_id: jifen-soa-E010
  legacy_type: enum
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 15
  legacy_end_line: 15
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeJpeasStatus.PENDING
  source: code
  repo: jifen-soa
  term: ExchangeJpeasStatus待处理
  scope: finance
  primary_field: ExchangeJpeasStatus.PENDING
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# ExchangeJpeasStatus待处理

## 定义
- ExchangeJpeasStatus: [E010]0=PENDING, [E011]1=JPEAS_SUCCESS, [E012]-1=FAILURE (last_verified:2026-11-02)。

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | ExchangeJpeasStatus待处理 |
| scope | finance |
| primary_field | `ExchangeJpeasStatus.PENDING` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#状态/枚举` |

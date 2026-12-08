---
schema_version: 1
id: FINANCE-GLS-032
type: glossary
title: 京豆对外门面（jifen-soa）
domain: finance
tags:
- 京豆对外门面（jifen-soa）
- 京豆 SOA 门面
- 须与「京豆运营平台 SOA」（另一构件
- 仅名称相近）区分
- finance
- finance-GLS-032
summary: 积分商城操作京豆的统一入口（对外 SOA 门面层）；把京豆账本的能力包装成业务化的发放 / 扣减 / 查询 / 回滚服务并做来源鉴权；自身不持余额，只转调账本落账。各兑换链路扣豆都先经此门面再到账本
confidence: tentative
source_refs:
- domains/finance/knowledge/glossary.md#京豆 / 积分余额生态术语（生态 wave 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-26'
review_cycle_days: 180
version: 1
related: []
fields:
  legacy_id: finance-GLS-032
  legacy_type: term
  legacy_path: domains/finance/knowledge/glossary.md
  legacy_line: 48
  legacy_end_line: 48
  last_verified_basis: legacy_last_verified
  arch: jifen-soa
  term: 京豆对外门面（jifen-soa）
  scope: finance
  primary_field: finance-GLS-032
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# 京豆对外门面（jifen-soa）

## 定义
| 京豆对外门面（jifen-soa） | [arch:jifen-soa] 积分商城操作京豆的统一入口（对外 SOA 门面层）；把京豆账本的能力包装成业务化的发放 / 扣减 / 查询 / 回滚服务并做来源鉴权；自身不持余额，只转调账本落账。各兑换链路扣豆都先经此门面再到账本 | 京豆 SOA 门面；须与「京豆运营平台 SOA」（另一构件，仅名称相近）区分 | [from:代码] |

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | 京豆对外门面（jifen-soa） |
| scope | finance |
| primary_field | `finance-GLS-032` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/glossary.md#京豆 / 积分余额生态术语（生态 wave 新增）` |

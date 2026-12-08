---
schema_version: 1
id: FINANCE-GLS-031
type: glossary
title: 京豆中台 / 京豆余额账本（jingbean-core）
domain: finance
tags:
- 京豆中台
- 京豆余额账本（jingbean-core）
- 旧称含糊的「外部积分系统
- 积分中台黑盒」实为此账本
- 勿再当外部黑盒
- finance
- finance-GLS-031
summary: C 端用户京豆余额的真正权威账本；记录每个用户的京豆余额（普通豆 + 按年份分槽的营销豆），单位是「豆」非「元」；所有兑换的京豆扣减最终都落到这里，扣减时以乐观锁防止超扣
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
  legacy_id: finance-GLS-031
  legacy_type: term
  legacy_path: domains/finance/knowledge/glossary.md
  legacy_line: 47
  legacy_end_line: 47
  last_verified_basis: legacy_last_verified
  arch: jingbean-core
  term: 京豆中台 / 京豆余额账本（jingbean-core）
  scope: finance
  primary_field: finance-GLS-031
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# 京豆中台 / 京豆余额账本（jingbean-core）

## 定义
| 京豆中台 / 京豆余额账本（jingbean-core） | [arch:jingbean-core] C 端用户京豆余额的真正权威账本；记录每个用户的京豆余额（普通豆 + 按年份分槽的营销豆），单位是「豆」非「元」；所有兑换的京豆扣减最终都落到这里，扣减时以乐观锁防止超扣 | 旧称含糊的「外部积分系统 / 积分中台黑盒」实为此账本，勿再当外部黑盒 | [from:代码] |

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | 京豆中台 / 京豆余额账本（jingbean-core） |
| scope | finance |
| primary_field | `finance-GLS-031` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/glossary.md#京豆 / 积分余额生态术语（生态 wave 新增）` |

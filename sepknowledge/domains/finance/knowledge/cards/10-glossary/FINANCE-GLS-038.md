---
schema_version: 1
id: FINANCE-GLS-038
type: glossary
title: 兑换两链路
domain: finance
tags:
- 兑换两链路
- 老链路
- 新链路
- 灰度白名单分流
- Path A
- finance
- finance-GLS-038
summary: 同一兑换入口（老架构核心枢纽）按活动商品灰度白名单分流的两条履约链路——老链路在老架构内部完成兑换（含多后端扣分）；新链路由核心枢纽把请求转发给新架构兑换系统完成（新系统扣豆经京豆门面落账，不经老架构积分模块、也不经积分发放中台）；两条链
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
  legacy_id: finance-GLS-038
  legacy_type: term
  legacy_path: domains/finance/knowledge/glossary.md
  legacy_line: 54
  legacy_end_line: 54
  last_verified_basis: legacy_last_verified
  arch: both
  term: 兑换两链路
  scope: finance
  primary_field: finance-GLS-038
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# 兑换两链路

## 定义
| 兑换两链路 | [arch:both] 同一兑换入口（老架构核心枢纽）按活动商品灰度白名单分流的两条履约链路——老链路在老架构内部完成兑换（含多后端扣分）；新链路由核心枢纽把请求转发给新架构兑换系统完成（新系统扣豆经京豆门面落账，不经老架构积分模块、也不经积分发放中台）；两条链路入口相同，按白名单决定走哪条 | 老链路 / 新链路、灰度白名单分流、Path A / Path B | [from:代码] |

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | 兑换两链路 |
| scope | finance |
| primary_field | `finance-GLS-038` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/glossary.md#京豆 / 积分余额生态术语（生态 wave 新增）` |

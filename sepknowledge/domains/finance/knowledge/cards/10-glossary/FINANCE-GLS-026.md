---
schema_version: 1
id: FINANCE-GLS-026
type: glossary
title: 积分渠道
domain: finance
tags:
- 积分渠道
- 渠道
- ScoreChannel
- 勿误解为「仅老架构独有的单层渠道」
- finance
- finance-GLS-026
summary: 对接积分扣减/发放后端的配置；双层并存、非迁移替代：老架构侧是「适配选择层」（决定一次积分操作落到哪个后端、用哪种对接方式）+ 返利与风控配置 ；积分发放中台侧是「SaaS 发放规则层」（各租户的发放规则）。两层职责不同
confidence: tentative
source_refs:
- domains/finance/knowledge/glossary.md#兑换与商品履约术语
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-26'
review_cycle_days: 180
version: 1
related: []
fields:
  legacy_id: finance-GLS-026
  legacy_type: term
  legacy_path: domains/finance/knowledge/glossary.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  term: 积分渠道
  scope: finance
  primary_field: finance-GLS-026
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# 积分渠道

## 定义
| 积分渠道 | 对接积分扣减/发放后端的配置；**双层并存、非迁移替代**：老架构侧是「适配选择层」（决定一次积分操作落到哪个后端、用哪种对接方式）+ 返利与风控配置 [arch:jd-sep]；积分发放中台侧是「SaaS 发放规则层」（各租户的发放规则）[arch:point-shop-sep-score]。两层职责不同 | 渠道、ScoreChannel；勿误解为「仅老架构独有的单层渠道」 | [from:代码] |

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | 积分渠道 |
| scope | finance |
| primary_field | `finance-GLS-026` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/glossary.md#兑换与商品履约术语` |

---
schema_version: 1
id: FINANCE-RULE-008
type: business-rule
title: 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金S…
domain: finance
tags:
- 支持两种支付方式
- 纯积分支付
- SCORE
- 和混合支付
- 积分
- 现金SCORE
- finance
- PayTypeEnum
summary: 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金SCORE AND MONEY)
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#支付规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R020
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 28
  legacy_end_line: 28
  last_verified_basis: legacy_last_verified
  code_anchor: PayTypeEnum
  rule_type: rule
  trigger: 支付规则
  conclusion: 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金SCORE AND MONEY)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金S…

## 定义
支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金SCORE AND MONEY)

## 结构
| R020 | 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金SCORE_AND_MONEY) | [from:fin-point-mall代码] PayTypeEnum | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#支付规则` |

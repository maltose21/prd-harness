---
schema_version: 1
id: FINANCE-RULE-014
type: business-rule
title: 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(N…
domain: finance
tags:
- 当前兑换仅支持活动商品兑换
- ACTIVITY
- 非活动商品兑换
- NOT
- 已废弃
- finance
- ExchangeTypeEnum
- finance-R041
summary: 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(NOT ACTIVITY)已废弃
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#活动规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R041
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeTypeEnum
  rule_type: rule
  trigger: 活动规则
  conclusion: 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(NOT ACTIVITY)已废弃
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(N…

## 定义
当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(NOT ACTIVITY)已废弃

## 结构
| R041 | 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(NOT_ACTIVITY)已废弃 | [from:fin-point-mall代码] ExchangeTypeEnum @Deprecated | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#活动规则` |

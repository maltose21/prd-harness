---
schema_version: 1
id: FINANCE-RULE-016
type: business-rule
title: 仅快递配送方式需要收货地址
domain: finance
tags:
- 仅快递配送方式需要收货地址
- finance
- DeliveryModeEnum.needAddress
- finance-R051
summary: 仅快递配送方式需要收货地址
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#配送规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R051
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 51
  legacy_end_line: 51
  last_verified_basis: legacy_last_verified
  code_anchor: DeliveryModeEnum.needAddress
  rule_type: rule
  trigger: 配送规则
  conclusion: 仅快递配送方式需要收货地址
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 仅快递配送方式需要收货地址

## 定义
仅快递配送方式需要收货地址

## 结构
| R051 | 仅快递配送方式需要收货地址 | [from:fin-point-mall代码] DeliveryModeEnum.needAddress | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#配送规则` |

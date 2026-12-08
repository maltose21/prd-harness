---
schema_version: 1
id: FINANCE-RULE-007
type: business-rule
title: 京东寄件(EXPRESS)、京东健康(ASK DOCTOR)、京东…
domain: finance
tags:
- 京东寄件
- EXPRESS
- 京东健康
- ASK
- DOCTOR
- 京东读书
- finance
- canCancelExchange=CANNOT_CANCEL_ONLY_SUCCESS
summary: 京东寄件(EXPRESS)、京东健康(ASK DOCTOR)、京东读书(READ BOOK)、体检(HEALTH CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#商品取消规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R012
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: canCancelExchange=CANNOT_CANCEL_ONLY_SUCCESS
  rule_type: rule
  trigger: 商品取消规则
  conclusion: 京东寄件(EXPRESS)、京东健康(ASK DOCTOR)、京东读书(READ BOOK)、体检(HEALTH CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京东寄件(EXPRESS)、京东健康(ASK DOCTOR)、京东…

## 定义
京东寄件(EXPRESS)、京东健康(ASK DOCTOR)、京东读书(READ BOOK)、体检(HEALTH CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消

## 结构
| R012 | 京东寄件(EXPRESS)、京东健康(ASK_DOCTOR)、京东读书(READ_BOOK)、体检(HEALTH_CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消 | [from:fin-point-mall代码] canCancelExchange=CANNOT_CANCEL_ONLY_SUCCESS | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#商品取消规则` |

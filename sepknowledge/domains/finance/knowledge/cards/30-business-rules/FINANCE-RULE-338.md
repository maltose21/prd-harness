---
schema_version: 1
id: FINANCE-RULE-338
type: business-rule
title: P-2000307 该权益不允许仅退积分
domain: finance
tags:
- P-2000307
- '2000307'
- 该权益不允许仅退积分该权益不允许仅退积分
- finance
- finance-EC-P-2000307-L357
summary: 该权益不允许仅退积分｜用户提示：该权益不允许仅退积分
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-2000307-L357
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 357
  legacy_end_line: 357
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
  conclusion: 该权益不允许仅退积分｜用户提示：该权益不允许仅退积分
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-2000307 该权益不允许仅退积分

## 定义
该权益不允许仅退积分｜用户提示：该权益不允许仅退积分

## 结构
| P-2000307 | 该权益不允许仅退积分 | 该权益不允许仅退积分 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件` |

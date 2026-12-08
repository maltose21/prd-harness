---
schema_version: 1
id: FINANCE-RULE-256
type: business-rule
title: P-7013 您选择的收货地址暂时不支持配送，请重新选择
domain: finance
tags:
- P-7013
- '7013'
- 您选择的收货地址暂时不支持配送
- 请重新选择您选择的收货地址暂时不支持配送
- 请重新选择
- finance
- finance-EC-P-7013-L261
summary: 您选择的收货地址暂时不支持配送，请重新选择｜用户提示：您选择的收货地址暂时不支持配送，请重新选择
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-7013-L261
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 261
  legacy_end_line: 261
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-7xxx 混合支付 / 京东内单 / 验证码
  conclusion: 您选择的收货地址暂时不支持配送，请重新选择｜用户提示：您选择的收货地址暂时不支持配送，请重新选择
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-7013 您选择的收货地址暂时不支持配送，请重新选择

## 定义
您选择的收货地址暂时不支持配送，请重新选择｜用户提示：您选择的收货地址暂时不支持配送，请重新选择

## 结构
| P-7013 | 您选择的收货地址暂时不支持配送，请重新选择 | 同左 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码` |

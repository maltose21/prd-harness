---
schema_version: 1
id: FINANCE-RULE-245
type: business-rule
title: P-7002 商家未开启现金支付
domain: finance
tags:
- P-7002
- '7002'
- 商家未开启现金支付商家未开启现金支付
- finance
- finance-EC-P-7002-L250
summary: 商家未开启现金支付｜用户提示：商家未开启现金支付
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
  legacy_id: finance-EC-P-7002-L250
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 250
  legacy_end_line: 250
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-7xxx 混合支付 / 京东内单 / 验证码
  conclusion: 商家未开启现金支付｜用户提示：商家未开启现金支付
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-7002 商家未开启现金支付

## 定义
商家未开启现金支付｜用户提示：商家未开启现金支付

## 结构
| P-7002 | 商家未开启现金支付 | 商家未开启现金支付 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码` |

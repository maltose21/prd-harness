---
schema_version: 1
id: FINANCE-RULE-433
type: business-rule
title: 6102 签名验证sepToken错误
domain: finance
tags:
- '6102'
- 签名验证
- 错误签名验证
- 错误
- finance
- finance-EC-6102-L507
summary: 签名验证sepToken错误｜用户提示：签名验证sepToken错误
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-6102-L507
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 507
  legacy_end_line: 507
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
  conclusion: 签名验证sepToken错误｜用户提示：签名验证sepToken错误
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 6102 签名验证sepToken错误

## 定义
签名验证sepToken错误｜用户提示：签名验证sepToken错误

## 结构
| 6102 | 签名验证sepToken错误 | 签名验证sepToken错误 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签` |

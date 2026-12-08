---
schema_version: 1
id: FINANCE-RULE-064
type: business-rule
title: P-1018 会员积分错误
domain: finance
tags:
- P-1018
- '1018'
- 会员积分错误会员积分错误
- finance
- finance-EC-P-1018-L48
summary: 会员积分错误｜用户提示：会员积分错误
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-1xxx 兑换提交 / 参数 / 资格 / 商品
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-1018-L48
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 48
  legacy_end_line: 48
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-1xxx 兑换提交 / 参数 / 资格 / 商品
  conclusion: 会员积分错误｜用户提示：会员积分错误
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-1018 会员积分错误

## 定义
会员积分错误｜用户提示：会员积分错误

## 结构
| P-1018 | 会员积分错误 | 会员积分错误 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-1xxx 兑换提交 / 参数 / 资格 / 商品` |

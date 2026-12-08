---
schema_version: 1
id: FINANCE-RULE-054
type: business-rule
title: P-1008 appid映射token错误
domain: finance
tags:
- P-1008
- '1008'
- 映射
- 错误
- 与
- 不匹配
- finance
- finance-EC-P-1008-L38
summary: appid映射token错误｜用户提示：appId与token不匹配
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
  legacy_id: finance-EC-P-1008-L38
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-1xxx 兑换提交 / 参数 / 资格 / 商品
  conclusion: appid映射token错误｜用户提示：appId与token不匹配
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-1008 appid映射token错误

## 定义
appid映射token错误｜用户提示：appId与token不匹配

## 结构
| P-1008 | appid映射token错误 | appId与token不匹配 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-1xxx 兑换提交 / 参数 / 资格 / 商品` |

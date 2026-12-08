---
schema_version: 1
id: FINANCE-RULE-161
type: business-rule
title: P-3158 兑换京东健康问诊权益异常
domain: finance
tags:
- P-3158
- '3158'
- 兑换京东健康问诊权益异常兑换京东健康问诊权益异常
- finance
- finance-EC-P-3158-L150
summary: 兑换京东健康问诊权益异常｜用户提示：兑换京东健康问诊权益异常
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-3xxx 活动 / 库存 / 积分 / 权益 / NFT / 取消
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-3158-L150
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 150
  legacy_end_line: 150
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-3xxx 活动 / 库存 / 积分 / 权益 / NFT / 取消
  conclusion: 兑换京东健康问诊权益异常｜用户提示：兑换京东健康问诊权益异常
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-3158 兑换京东健康问诊权益异常

## 定义
兑换京东健康问诊权益异常｜用户提示：兑换京东健康问诊权益异常

## 结构
| P-3158 | 兑换京东健康问诊权益异常 | 兑换京东健康问诊权益异常 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-3xxx 活动 / 库存 / 积分 / 权益 / NFT / 取消` |

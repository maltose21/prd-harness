---
schema_version: 1
id: FINANCE-RULE-497
type: business-rule
title: 2000206 您已兑换过，请查看兑换记录！
domain: finance
tags:
- '2000206'
- 您已兑换过
- 请查看兑换记录
- finance
- finance-EC-2000206-L590
summary: 您已兑换过，请查看兑换记录！｜用户提示：您已兑换过，请查看兑换记录！
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#长码 取消兑换增量 / 转发新积分商城
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-2000206-L590
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 590
  legacy_end_line: 590
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 长码 取消兑换增量 / 转发新积分商城
  conclusion: 您已兑换过，请查看兑换记录！｜用户提示：您已兑换过，请查看兑换记录！
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 2000206 您已兑换过，请查看兑换记录！

## 定义
您已兑换过，请查看兑换记录！｜用户提示：您已兑换过，请查看兑换记录！

## 结构
| 2000206 | 您已兑换过，请查看兑换记录！ | 您已兑换过，请查看兑换记录！ |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#长码 取消兑换增量 / 转发新积分商城` |

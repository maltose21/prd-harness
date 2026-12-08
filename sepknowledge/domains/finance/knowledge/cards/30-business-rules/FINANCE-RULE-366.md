---
schema_version: 1
id: FINANCE-RULE-366
type: business-rule
title: 2003 没有查询到用户积分余额
domain: finance
tags:
- '2003'
- 没有查询到用户积分余额没有查询到用户积分余额
- finance
- finance-EC-2003-L428
summary: 没有查询到用户积分余额｜用户提示：没有查询到用户积分余额
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#2xxx 积分查询 / 积分体系
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-2003-L428
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 428
  legacy_end_line: 428
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 2xxx 积分查询 / 积分体系
  conclusion: 没有查询到用户积分余额｜用户提示：没有查询到用户积分余额
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 2003 没有查询到用户积分余额

## 定义
没有查询到用户积分余额｜用户提示：没有查询到用户积分余额

## 结构
| 2003 | 没有查询到用户积分余额 | 没有查询到用户积分余额 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#2xxx 积分查询 / 积分体系` |

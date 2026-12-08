---
schema_version: 1
id: FINANCE-RULE-374
type: business-rule
title: 2011 没有查询到用户冻结积分明细
domain: finance
tags:
- '2011'
- 没有查询到用户冻结积分明细没有查询到用户冻结积分明细
- finance
- finance-EC-2011-L436
summary: 没有查询到用户冻结积分明细｜用户提示：没有查询到用户冻结积分明细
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
  legacy_id: finance-EC-2011-L436
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 436
  legacy_end_line: 436
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 2xxx 积分查询 / 积分体系
  conclusion: 没有查询到用户冻结积分明细｜用户提示：没有查询到用户冻结积分明细
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 2011 没有查询到用户冻结积分明细

## 定义
没有查询到用户冻结积分明细｜用户提示：没有查询到用户冻结积分明细

## 结构
| 2011 | 没有查询到用户冻结积分明细 | 没有查询到用户冻结积分明细 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#2xxx 积分查询 / 积分体系` |

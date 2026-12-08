---
schema_version: 1
id: FINANCE-RULE-371
type: business-rule
title: 2008 当前积分计划类型不支持领取
domain: finance
tags:
- '2008'
- 当前积分计划类型不支持领取当前积分计划类型不支持领取
- finance
- finance-EC-2008-L433
summary: 当前积分计划类型不支持领取｜用户提示：当前积分计划类型不支持领取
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
  legacy_id: finance-EC-2008-L433
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 433
  legacy_end_line: 433
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 2xxx 积分查询 / 积分体系
  conclusion: 当前积分计划类型不支持领取｜用户提示：当前积分计划类型不支持领取
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 2008 当前积分计划类型不支持领取

## 定义
当前积分计划类型不支持领取｜用户提示：当前积分计划类型不支持领取

## 结构
| 2008 | 当前积分计划类型不支持领取 | 当前积分计划类型不支持领取 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#2xxx 积分查询 / 积分体系` |

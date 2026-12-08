---
schema_version: 1
id: FINANCE-RULE-476
type: business-rule
title: 9996 用户PIN异常
domain: finance
tags:
- '9996'
- 用户
- 异常用户
- 异常
- finance
- finance-EC-9996-L565
summary: 用户PIN异常｜用户提示：用户PIN异常
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-9996-L565
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 565
  legacy_end_line: 565
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 9xxx 系统级 / 页面 / 验签 / 用户态
  conclusion: 用户PIN异常｜用户提示：用户PIN异常
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 9996 用户PIN异常

## 定义
用户PIN异常｜用户提示：用户PIN异常

## 结构
| 9996 | 用户PIN异常 | 用户PIN异常 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态` |

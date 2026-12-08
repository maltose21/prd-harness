---
schema_version: 1
id: FINANCE-RULE-506
type: business-rule
title: 60141 活动商品不存在
domain: finance
tags:
- '60141'
- 活动商品不存在
- finance
- finance-EC-60141-L617
summary: 活动商品不存在｜用户提示：
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-60141-L617
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 617
  legacy_end_line: 617
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 活动商品库存归还（release 2026-06-12 新增功能）
  conclusion: 活动商品不存在｜用户提示：
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 60141 活动商品不存在

## 定义
活动商品不存在｜用户提示：

## 结构
| 60141 | 活动商品不存在 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）` |

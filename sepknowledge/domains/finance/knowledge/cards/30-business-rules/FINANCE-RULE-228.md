---
schema_version: 1
id: FINANCE-RULE-228
type: business-rule
title: P-6006 地址条数过多，请修改或删除
domain: finance
tags:
- P-6006
- '6006'
- 地址条数过多
- 请修改或删除地址条数过多
- 请修改或删除
- finance
- finance-EC-P-6006-L229
summary: 地址条数过多，请修改或删除｜用户提示：地址条数过多，请修改或删除
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-6xxx 地址管理 / 门店 / 取消 / 超时
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-6006-L229
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 229
  legacy_end_line: 229
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-6xxx 地址管理 / 门店 / 取消 / 超时
  conclusion: 地址条数过多，请修改或删除｜用户提示：地址条数过多，请修改或删除
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-6006 地址条数过多，请修改或删除

## 定义
地址条数过多，请修改或删除｜用户提示：地址条数过多，请修改或删除

## 结构
| P-6006 | 地址条数过多，请修改或删除 | 地址条数过多，请修改或删除 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-6xxx 地址管理 / 门店 / 取消 / 超时` |

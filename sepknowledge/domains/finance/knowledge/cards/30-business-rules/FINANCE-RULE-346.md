---
schema_version: 1
id: FINANCE-RULE-346
type: business-rule
title: error-codes · 跨行业 / 白条会籍专用长码
domain: finance
tags:
- error-codes
- 跨行业 / 白条会籍专用长码
- finance
- finance:error-codes.md#跨行业 / 白条会籍专用长码
summary: 跨行业 / 白条会籍专用长码
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#跨行业 / 白条会籍专用长码
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#跨行业 / 白条会籍专用长码
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 372
  legacy_end_line: 378
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 跨行业 / 白条会籍专用长码
  conclusion: 跨行业 / 白条会籍专用长码
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 跨行业 / 白条会籍专用长码

## 定义
跨行业 / 白条会籍专用长码

## 结构
#### 跨行业 / 白条会籍专用长码

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-1260002033 | 一号店开卡资格验查未通过（风控） | 您暂不满足会籍开通条件 去看看其他权益吧~ |
| P-1260002088 | 超过了单人可拥有会籍时长上限 | 您暂不满足会籍开通条件 去看看其他权益吧~ |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#跨行业 / 白条会籍专用长码` |

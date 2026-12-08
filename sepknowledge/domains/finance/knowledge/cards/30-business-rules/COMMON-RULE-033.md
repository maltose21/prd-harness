---
schema_version: 1
id: COMMON-RULE-033
type: business-rule
title: prd-process-rules · 二、知识库管理
domain: common
tags:
- prd-process-rules
- 二、知识库管理
- common
- common:prd-process-rules.md#二、知识库管理
summary: 二、知识库管理
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#二、知识库管理
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#二、知识库管理
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 43
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、知识库管理
  conclusion: 二、知识库管理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 二、知识库管理

## 定义
二、知识库管理

## 结构
#### 二、知识库管理

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#二、知识库管理` |

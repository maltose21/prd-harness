---
schema_version: 1
id: COMMON-RULE-107
type: business-rule
title: thinking-patterns-framework · 一、需…
domain: common
tags:
- thinking-patterns-framework
- 一、需求拆分思维（M1-M3）
- common
- common:thinking-patterns-framework.md#一、需求拆分思维（M1-M3）
summary: 一、需求拆分思维（M1-M3）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#一、需求拆分思维（M1-M3）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#一、需求拆分思维（M1-M3）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 42
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、需求拆分思维（M1-M3）
  conclusion: 一、需求拆分思维（M1-M3）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 一、需…

## 定义
一、需求拆分思维（M1-M3）

## 结构
#### 一、需求拆分思维（M1-M3）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#一、需求拆分思维（M1-M3）` |

---
schema_version: 1
id: FINANCE-RULE-556
type: business-rule
title: requirement-type-spines · 一、轴1：核心…
domain: finance
tags:
- requirement-type-spines
- 一、轴1：核心动作类型（决定 Step
- finance
- finance:requirement-type-spines.md#一、轴1：核心动作类型（决定 Step 2-3 构造骨架）
summary: 一、轴1：核心动作类型（决定 Step 2-3 构造骨架）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#一、轴1：核心动作类型（决定 Step 2-3 构造骨架）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#一、轴1：核心动作类型（决定 Step 2-3 构造骨架）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 43
  legacy_end_line: 46
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、轴1：核心动作类型（决定 Step 2-3 构造骨架）
  conclusion: 一、轴1：核心动作类型（决定 Step 2-3 构造骨架）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 一、轴1：核心…

## 定义
一、轴1：核心动作类型（决定 Step 2-3 构造骨架）

## 结构
#### 一、轴1：核心动作类型（决定 Step 2-3 构造骨架）

四类 MECE（互斥穷尽）。判定看"这个功能点对一个商品/一笔资产做的核心动作是什么"。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#一、轴1：核心动作类型（决定 Step 2-3 构造骨架）` |

---
schema_version: 1
id: FINANCE-RULE-520
type: business-rule
title: factor-index · 用法
domain: finance
tags:
- factor-index
- 用法
- finance
- finance:factor-index.md#用法
summary: 用法
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#用法
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#用法
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 122
  legacy_end_line: 124
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 用法
  conclusion: 用法
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 用法

## 定义
用法

## 结构
#### 用法
1. 判类型(+拓扑+非拓扑新轴闸) → 2. 看该类型在 spines 的 Step2-3 必扫(🔴) → 3. 按概念触发补 🟡 → 4. 🟢 仅命中对应场景(改单/转赠)才展开。
**不要每个功能点都扫全部因子**——按类型+频率分层定位。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#用法` |

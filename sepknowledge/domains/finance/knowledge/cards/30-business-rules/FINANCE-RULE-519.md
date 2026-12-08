---
schema_version: 1
id: FINANCE-RULE-519
type: business-rule
title: factor-index · 元特征（MF,贯穿所有类型,写完回看)
domain: finance
tags:
- factor-index
- 元特征（MF,贯穿所有类型,写完回看)
- finance
- finance:factor-index.md#元特征（MF,贯穿所有类型,写完回看)
summary: 元特征（MF,贯穿所有类型,写完回看)
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#元特征（MF,贯穿所有类型,写完回看)
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#元特征（MF,贯穿所有类型,写完回看)
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 116
  legacy_end_line: 121
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 元特征（MF,贯穿所有类型,写完回看)
  conclusion: 元特征（MF,贯穿所有类型,写完回看)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 元特征（MF,贯穿所有类型,写完回看)

## 定义
元特征（MF,贯穿所有类型,写完回看)

## 结构
#### 元特征（MF,贯穿所有类型,写完回看)
| ID | 一句话 | 定义位置 |
|----|--------|---------|
| MF1-MF7 | 穷举/决策痕迹/边界封闭/自包含/对照/举例验证/来源标注意识 | 框架 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#元特征（MF,贯穿所有类型,写完回看)` |

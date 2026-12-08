---
schema_version: 1
id: COMMON-RULE-085
type: business-rule
title: requirements-dimensions · 维度质量要求
domain: common
tags:
- requirements-dimensions
- 维度质量要求
- common
- common:requirements-dimensions.md#维度质量要求
summary: 维度质量要求
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#维度质量要求
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#维度质量要求
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 118
  legacy_end_line: 123
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 维度质量要求
  conclusion: 维度质量要求
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 维度质量要求

## 定义
维度质量要求

## 结构
##### 维度质量要求

- 每个维度必须有"判断依据"（不能是凭感觉加的）
- 维度不重叠（两个维度不能问同一件事的不同表述）
- 维度可选值必须穷举（含"不适用/不区分"选项）
- 每半年 review 一次：没有触发过的维度考虑降级为"可选检查"

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#维度质量要求` |

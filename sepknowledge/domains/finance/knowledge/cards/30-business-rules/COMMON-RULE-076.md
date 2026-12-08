---
schema_version: 1
id: COMMON-RULE-076
type: business-rule
title: requirements-dimensions · 需求分析必确认…
domain: common
tags:
- requirements-dimensions
- 需求分析必确认维度
- common
- common:requirements-dimensions.md#需求分析必确认维度
summary: 需求分析必确认维度
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#需求分析必确认维度
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#需求分析必确认维度
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 42
  legacy_end_line: 51
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 需求分析必确认维度
  conclusion: 需求分析必确认维度
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 需求分析必确认…

## 定义
需求分析必确认维度

## 结构
#### 需求分析必确认维度

> 任何涉及本模块的需求，以下维度必须有明确答案（BRD已给 / 知识库或代码可定 / 按自决闸代拍 / 唯一 `[产品]` 问题确认）。
> 如果 BRD 未提及某维度，先查知识库、代码事实和同类历史；能自决就写 `⚠️ [代拍决策:产品]` + 依据 + “不对就改”，只有真取决于 PM 主观意图且破坏半径最大的才进入唯一 `[产品]` 问题候选。

| # | 维度 | 可选值 | 判断依据 | 不确认的后果 |
|---|------|--------|---------|-------------|
| RD1 | ... | ... | ... | ... |
```

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#需求分析必确认维度` |

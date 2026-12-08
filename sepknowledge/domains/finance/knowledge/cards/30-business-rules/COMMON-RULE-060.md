---
schema_version: 1
id: COMMON-RULE-060
type: business-rule
title: 'prd-standard · L1-5: 边界/异常有明确状态'
domain: common
tags:
- prd-standard
- 'L1-5: 边界/异常有明确状态'
- common
- 'common:prd-standard.md#L1-5: 边界/异常有明确状态'
summary: 'L1-5: 边界/异常有明确状态'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-5: 边界/异常有明确状态'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-5: 边界/异常有明确状态'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 89
  legacy_end_line: 94
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-5: 边界/异常有明确状态'
  conclusion: 'L1-5: 边界/异常有明确状态'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-5: 边界/异常有明确状态

## 定义
L1-5: 边界/异常有明确状态

## 结构
##### L1-5: 边界/异常有明确状态
- **规则**：每个功能点的边界条件和异常场景字段不为空
- **验证方式**：检查每个 `### 3.x` 的边界/异常子字段
- **边界条件**：`⚠️ [代拍决策:产品]` + 候选方案 + 依据算通过；唯一产品问题可标 `⚠️ [需确认:产品]`
- **不满足时**：降级 — Writer 提供候选方案并按自决闸标 `⚠️ [代拍决策:产品]` + 依据

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-5: 边界/异常有明确状态` |

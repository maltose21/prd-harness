---
schema_version: 1
id: COMMON-RULE-045
type: business-rule
title: prd-process-rules · 为什么是强制步骤
domain: common
tags:
- prd-process-rules
- 为什么是强制步骤
- common
- common:prd-process-rules.md#为什么是强制步骤
summary: 为什么是强制步骤
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#为什么是强制步骤
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#为什么是强制步骤
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 141
  legacy_end_line: 144
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 为什么是强制步骤
  conclusion: 为什么是强制步骤
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 为什么是强制步骤

## 定义
为什么是强制步骤

## 结构
##### 为什么是强制步骤

实际使用中发现：术语归属错误（如"赠卡属于底层系统"实际应归本系统）、新旧策略关系未识别（如新策略是替代还是并行）、越界需求混入（如"活动编辑"不属于本系统），都是等 PM 追问后才补做的核对。核对环节必须内嵌在流程中，而不是后来追问时才做。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#为什么是强制步骤` |

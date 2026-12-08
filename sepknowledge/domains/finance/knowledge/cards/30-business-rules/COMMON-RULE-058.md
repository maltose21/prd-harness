---
schema_version: 1
id: COMMON-RULE-058
type: business-rule
title: 'prd-standard · L1-2: 无冗余追问'
domain: common
tags:
- prd-standard
- 'L1-2: 无冗余追问'
- common
- 'common:prd-standard.md#L1-2: 无冗余追问'
summary: 'L1-2: 无冗余追问'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-2: 无冗余追问'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-2: 无冗余追问'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 71
  legacy_end_line: 76
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-2: 无冗余追问'
  conclusion: 'L1-2: 无冗余追问'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-2: 无冗余追问

## 定义
L1-2: 无冗余追问

## 结构
##### L1-2: 无冗余追问
- **规则**：PRD 中的 [产品] 问题，Core KB 中没有已有答案
- **验证方式**：Reviewer 对每个问题搜索 KB，已有答案则标记冗余
- **边界条件**：KB 有模糊/低置信度记录的问题不算冗余
- **不满足时**：降级 — Writer 用 KB 内容填充，标注来源

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-2: 无冗余追问` |

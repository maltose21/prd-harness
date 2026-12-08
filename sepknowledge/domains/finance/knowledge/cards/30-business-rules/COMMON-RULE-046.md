---
schema_version: 1
id: COMMON-RULE-046
type: business-rule
title: prd-process-rules · 5. 置信度门槛
domain: common
tags:
- prd-process-rules
- 5. 置信度门槛
- common
- common:prd-process-rules.md#5. 置信度门槛
summary: 5. 置信度门槛
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#5. 置信度门槛
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#5. 置信度门槛
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 145
  legacy_end_line: 148
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. 置信度门槛
  conclusion: 5. 置信度门槛
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 5. 置信度门槛

## 定义
5. 置信度门槛

## 结构
##### 5. 置信度门槛

只有 `[已确认]` 和 `[代码验证]` 级别的知识条目可作为交叉验证依据。`[AI提取]` 或 `[需验证]` 级别的条目不能用于判定归属错误或标记冲突——避免用未经证实的知识去否定 BRD 原文。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#5. 置信度门槛` |

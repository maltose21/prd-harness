---
schema_version: 1
id: COMMON-RULE-083
type: business-rule
title: requirements-dimensions · 六、维度积累机制
domain: common
tags:
- requirements-dimensions
- 六、维度积累机制
- common
- common:requirements-dimensions.md#六、维度积累机制
summary: 六、维度积累机制
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#六、维度积累机制
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#六、维度积累机制
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 107
  legacy_end_line: 108
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、维度积累机制
  conclusion: 六、维度积累机制
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 六、维度积累机制

## 定义
六、维度积累机制

## 结构
#### 六、维度积累机制

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#六、维度积累机制` |

---
schema_version: 1
id: COMMON-RULE-075
type: business-rule
title: requirements-dimensions · 三、模块级必确…
domain: common
tags:
- requirements-dimensions
- 三、模块级必确认维度（结构规范）
- common
- common:requirements-dimensions.md#三、模块级必确认维度（结构规范）
summary: 三、模块级必确认维度（结构规范）
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#三、模块级必确认维度（结构规范）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#三、模块级必确认维度（结构规范）
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 37
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、模块级必确认维度（结构规范）
  conclusion: 三、模块级必确认维度（结构规范）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 三、模块级必确…

## 定义
三、模块级必确认维度（结构规范）

## 结构
#### 三、模块级必确认维度（结构规范）

各模块知识文件（`applications/<module>/knowledge/`）中应包含以下 section：

```markdown

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#三、模块级必确认维度（结构规范）` |

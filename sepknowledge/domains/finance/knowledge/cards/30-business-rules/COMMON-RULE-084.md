---
schema_version: 1
id: COMMON-RULE-084
type: business-rule
title: requirements-dimensions · 新增维度的来源
domain: common
tags:
- requirements-dimensions
- 新增维度的来源
- common
- common:requirements-dimensions.md#新增维度的来源
summary: 新增维度的来源
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#新增维度的来源
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#新增维度的来源
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 109
  legacy_end_line: 117
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 新增维度的来源
  conclusion: 新增维度的来源
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 新增维度的来源

## 定义
新增维度的来源

## 结构
##### 新增维度的来源

| 触发事件 | 动作 |
|---------|------|
| PM 纠正"你怎么没问 XX" | 往对应模块维度表加一行 |
| 历史 PRD 中反复出现某分叉点 | 提炼为模块维度 |
| Learned Rule 涉及分叉判断 | 同步到对应模块维度表 |
| /harvest 时发现 PRD 有遗漏导致返工 | 回溯加维度 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#新增维度的来源` |

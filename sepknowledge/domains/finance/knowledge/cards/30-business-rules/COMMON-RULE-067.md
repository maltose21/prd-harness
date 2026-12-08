---
schema_version: 1
id: COMMON-RULE-067
type: business-rule
title: 'prd-standard · L2-3: 历史坑已处理'
domain: common
tags:
- prd-standard
- 'L2-3: 历史坑已处理'
- common
- 'common:prd-standard.md#L2-3: 历史坑已处理'
summary: 'L2-3: 历史坑已处理'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L2-3: 历史坑已处理'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L2-3: 历史坑已处理'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 152
  legacy_end_line: 157
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L2-3: 历史坑已处理'
  conclusion: 'L2-3: 历史坑已处理'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L2-3: 历史坑已处理

## 定义
L2-3: 历史坑已处理

## 结构
##### L2-3: 历史坑已处理
- **规则**：Core KB 模块文件中"历史坑与已排除方案"的相关条目，在 PRD 中有对应说明
- **验证方式**：Reviewer 检查相关历史坑是否在 PRD 中被提及或规避
- **边界条件**：与本次需求场景无关的历史坑不算
- **不满足时**：降级 — 在 §7 添加历史坑提醒

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L2-3: 历史坑已处理` |

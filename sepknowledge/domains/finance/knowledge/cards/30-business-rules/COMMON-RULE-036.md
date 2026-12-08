---
schema_version: 1
id: COMMON-RULE-036
type: business-rule
title: prd-process-rules · 变更流程
domain: common
tags:
- prd-process-rules
- 变更流程
- common
- common:prd-process-rules.md#变更流程
summary: 变更流程
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#变更流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#变更流程
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 65
  legacy_end_line: 71
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 变更流程
  conclusion: 变更流程
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 变更流程

## 定义
变更流程

## 结构
##### 变更流程

所有知识库变更（learned-rules / glossary / constitution 更新）：
1. Session 结束时展示提议清单
2. PM 选择 [全部写入] / [逐条确认] / [跳过]
3. 被拒绝的条目标记为「仅本次有效」

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#变更流程` |

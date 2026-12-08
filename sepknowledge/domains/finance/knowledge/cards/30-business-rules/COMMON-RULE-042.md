---
schema_version: 1
id: COMMON-RULE-042
type: business-rule
title: prd-process-rules · 1. 职责边界过滤（Pha…
domain: common
tags:
- prd-process-rules
- 1. 职责边界过滤（Phase 0）
- common
- common:prd-process-rules.md#1. 职责边界过滤（Phase 0）
summary: 1. 职责边界过滤（Phase 0）
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#1. 职责边界过滤（Phase 0）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#1. 职责边界过滤（Phase 0）
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 115
  legacy_end_line: 120
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 职责边界过滤（Phase 0）
  conclusion: 1. 职责边界过滤（Phase 0）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 1. 职责边界过滤（Pha…

## 定义
1. 职责边界过滤（Phase 0）

## 结构
##### 1. 职责边界过滤（Phase 0）

读取 `domains/finance/knowledge/product-scope.md` "做什么/不做什么"，逐条过滤 BRD/需求中的每个需求项：
- 属于"不做什么" → 排除，标注原因
- 边界模糊 → 先查 product-scope / system-overview / capability-map / 同类历史并按自决闸收敛；仍真取决于 PM 主观意图时，才作为唯一 `[产品]` 问题候选

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#1. 职责边界过滤（Phase 0）` |

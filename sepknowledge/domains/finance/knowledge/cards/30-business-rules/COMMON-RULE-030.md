---
schema_version: 1
id: COMMON-RULE-030
type: business-rule
title: prd-process-rules · 追问上限与自决策略
domain: common
tags:
- prd-process-rules
- 追问上限与自决策略
- common
- common:prd-process-rules.md#追问上限与自决策略
summary: 追问上限与自决策略
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#追问上限与自决策略
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#追问上限与自决策略
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 22
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 追问上限与自决策略
  conclusion: 追问上限与自决策略
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 追问上限与自决策略

## 定义
追问上限与自决策略

## 结构
##### 追问上限与自决策略

- `[产品]` 追问：整个 PRD 流程（extract→design(按需)→draft→prototype→deliver）只保留 1 个最关键问题，当场问 PM。
- 其余本来可能问 PM 的事项，一律先自决：给出默认决策、依据和一句“不对就改”，写入产出物的「代拍决策」而不是「待确认问题」。
- `[业务]` 和 `[研发]` 不计入 1 个上限，可收集到输出文档但不阻塞流程。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#追问上限与自决策略` |

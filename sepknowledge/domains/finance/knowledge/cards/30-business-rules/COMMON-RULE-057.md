---
schema_version: 1
id: COMMON-RULE-057
type: business-rule
title: 'prd-standard · L1-1: 业务规则与 Core 知…'
domain: common
tags:
- prd-standard
- 'L1-1: 业务规则与 Core 知识库'
- common
- 'common:prd-standard.md#L1-1: 业务规则与 Core 知识库一致'
summary: 'L1-1: 业务规则与 Core 知识库一致'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-1: 业务规则与 Core 知识库一致'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-1: 业务规则与 Core 知识库一致'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 65
  legacy_end_line: 70
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-1: 业务规则与 Core 知识库一致'
  conclusion: 'L1-1: 业务规则与 Core 知识库一致'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-1: 业务规则与 Core 知…

## 定义
L1-1: 业务规则与 Core 知识库一致

## 结构
##### L1-1: 业务规则与 Core 知识库一致
- **规则**：PRD 中每条 `[from:core]` 标注的规则，与 domains/finance/knowledge/ 与 applications/<module>/knowledge/ 中的对应内容语义一致
- **验证方式**：Reviewer 独立从 Core KB 查验每条规则
- **边界条件**：KB 无记录但 Writer 已按自决闸标 `⚠️ [代拍决策:产品]` + 依据，或保留为唯一 `[需确认:产品]`，算通过
- **不满足时**：降级 — 按自决闸补 `⚠️ [代拍决策:产品]` + 依据；真不可自决且未用唯一名额时才标 `[需确认:产品]`，不阻塞

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-1: 业务规则与 Core 知识库一致` |

---
schema_version: 1
id: FINANCE-RULE-570
type: business-rule
title: requirements-dimensions-domain ·…（2）
domain: finance
tags:
- requirements-dimensions-domain
- 与模块级维度的关系
- finance
- finance:requirements-dimensions-domain.md#与模块级维度的关系
summary: 与模块级维度的关系
confidence: tentative
source_refs:
- domains/finance/knowledge/requirements-dimensions-domain.md#与模块级维度的关系
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirements-dimensions-domain.md#与模块级维度的关系
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirements-dimensions-domain.md
  legacy_line: 23
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 与模块级维度的关系
  conclusion: 与模块级维度的关系
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions-domain ·…（2）

## 定义
与模块级维度的关系

## 结构
#### 与模块级维度的关系

- 通用维度（common）+ 域维度（本文件）= 无模块知识时的完整兜底集。
- 模块级维度（`applications/<module>/knowledge/` 中的「需求分析必确认维度」section）优先于兜底维度；命中模块维度时以模块维度为准，未命中再退回兜底集。
- D4 商品类型的具体取值以 `applications/ware-stock/knowledge/` 的商品类型体系为单一真相源。
- D7 架构归属的判定依据以 `domains/finance/knowledge/architecture/capability-map.md` 能力矩阵为准。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirements-dimensions-domain.md#与模块级维度的关系` |

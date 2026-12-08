---
schema_version: 1
id: FINANCE-RULE-711
type: business-rule
title: writer-step-checklist · 交稿前高频坑自检…
domain: finance
tags:
- writer-step-checklist
- 交稿前高频坑自检 Gate（输出 v{N
- finance
- finance:writer-step-checklist.md#交稿前高频坑自检 Gate（输出 v{N} 前最后一关）
summary: 交稿前高频坑自检 Gate（输出 v{N} 前最后一关）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#交稿前高频坑自检 Gate（输出 v{N} 前最后一关）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#交稿前高频坑自检 Gate（输出 v{N} 前最后一关）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 112
  legacy_end_line: 116
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 交稿前高频坑自检 Gate（输出 v{N} 前最后一关）
  conclusion: 交稿前高频坑自检 Gate（输出 v{N} 前最后一关）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · 交稿前高频坑自检…

## 定义
交稿前高频坑自检 Gate（输出 v{N} 前最后一关）

## 结构
#### 交稿前高频坑自检 Gate（输出 v{N} 前最后一关）

> 从历史 PRD 的 Reviewer 发现聚类出的跨类型高频坑，逐条**先判适用再查**，不适用不强凑。
> 通用 G1-G4 来自 realprd 跨项目实证；G5-G9 是积分商城域专属（STK/LIM/CN + 架构归属 + 现状事实闸 + 金额资损自决闸）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#交稿前高频坑自检 Gate（输出 v{N} 前最后一关）` |

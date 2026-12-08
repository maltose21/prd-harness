---
schema_version: 1
id: COMMON-RULE-004
type: business-rule
title: action-entry-path-matrix · 二、判据 B…
domain: common
tags:
- action-entry-path-matrix
- 二、判据 B「查看入口独立性」加强判据（
- common
- common:action-entry-path-matrix.md#二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）
summary: 二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md#二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 45
  legacy_end_line: 48
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）
  conclusion: 二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix · 二、判据 B…

## 定义
二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）

## 结构
#### 二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）

判据 B 判缺逻辑比其余三条微妙，单独展开——因为它"看起来写了入口"，实则查看蹭了创建的入口。**且实测证明它 grep 抓不干净，必须人工解引用 + 语义判**。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#二、判据 B「查看入口独立性」加强判据（真实 7 篇最高频错法 5/7）` |

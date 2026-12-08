---
schema_version: 1
id: COMMON-RULE-027
type: business-rule
title: prd-process-rules
domain: common
tags:
- prd-process-rules
- 过程规则详述
- 追问
- 知识库管理
- 过程记录的详细操作规则
- 中的核心原则是
- 什么不可违反
- 本文件是
summary: PRD 过程规则详述 追问、知识库管理、过程记录的详细操作规则。AGENTS.md/CLAUDE.md 中的核心原则是"什么不可违反"，本文件是"具体怎么做"。 ---
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 1
  legacy_end_line: 6
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: PRD 过程规则详述 追问、知识库管理、过程记录的详细操作规则。AGENTS.md/CLAUDE.md 中的核心原则是"什么不可违反"，本文件是"具体怎么做"。 ---
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules

## 定义
PRD 过程规则详述 追问、知识库管理、过程记录的详细操作规则。AGENTS.md/CLAUDE.md 中的核心原则是"什么不可违反"，本文件是"具体怎么做"。 ---

## 结构
### PRD 过程规则详述

> 追问、知识库管理、过程记录的详细操作规则。AGENTS.md/CLAUDE.md 中的核心原则是"什么不可违反"，本文件是"具体怎么做"。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#文件引言` |

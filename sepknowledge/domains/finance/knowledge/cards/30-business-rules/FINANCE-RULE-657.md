---
schema_version: 1
id: FINANCE-RULE-657
type: business-rule
title: thinking-model-checklist
domain: finance
tags:
- thinking-model-checklist
- 思维模式
- 基于
- 思维模式框架
- 时逐条检查
- 来源
- 移植自卡中台
- 模式定义领域通用
summary: PRD 思维模式 Reviewer Checklist 基于 M1-M17 思维模式框架，在 PRD review 时逐条检查。 来源： common/knowledge/thinking-patterns-framework.md
  （移植自卡中台，模式定义领域通用） 词汇已适配积分商城；模式与达标标准为领域通用结构…
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 1
  legacy_end_line: 8
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: PRD 思维模式 Reviewer Checklist 基于 M1-M17 思维模式框架，在 PRD review 时逐条检查。 来源： common/knowledge/thinking-patterns-framework.md
    （移植自卡中台，模式定义领域通用） 词汇已适配积分商城；模式与达标标准为领域通用结构…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist

## 定义
PRD 思维模式 Reviewer Checklist 基于 M1-M17 思维模式框架，在 PRD review 时逐条检查。 来源： common/knowledge/thinking-patterns-framework.md （移植自卡中台，模式定义领域通用） 词汇已适配积分商城；模式与达标标准为领域通用结构…

## 结构
### PRD 思维模式 Reviewer Checklist

> 基于 M1-M17 思维模式框架，在 PRD review 时逐条检查。
> 来源：`common/knowledge/thinking-patterns-framework.md`（移植自卡中台，模式定义领域通用）
> 词汇已适配积分商城；模式与达标标准为领域通用结构。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#文件引言` |

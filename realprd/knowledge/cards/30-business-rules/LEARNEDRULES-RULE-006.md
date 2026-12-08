---
schema_version: 1
id: LEARNEDRULES-RULE-006
type: business-rule
title: learned-rules · 卡中台 — 知识库边界
domain: learned-rules
tags:
- 卡中台
- —
- 知识库边界
- learned-rules
- learned-rules:卡中台 — 知识库边界
summary: 卡中台 — 知识库边界 LR-006 - 规则 ：知识库只记录系统现有事实（"是什么"），不记录需求/PRD中的计划变更（"要变成什么"）。需求上线落地变为系统事实后，再通过 /harvest 沉淀。 - 置信度 ：confirmed
  - 来源 ：历史知识访谈 session PM明确指示 2026-06-15 -…
confidence: tentative
source_refs:
- knowledge/domain/learned-rules.md#卡中台 — 知识库边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: learned-rules:卡中台 — 知识库边界
  legacy_type: section
  legacy_path: domain/learned-rules.md
  legacy_line: 68
  legacy_end_line: 75
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡中台 — 知识库边界
  conclusion: 卡中台 — 知识库边界 LR-006 - 规则 ：知识库只记录系统现有事实（"是什么"），不记录需求/PRD中的计划变更（"要变成什么"）。需求上线落地变为系统事实后，再通过 /harvest 沉淀。 - 置信度 ：confirmed
    - 来源 ：历史知识访谈 session PM明确指示 2026-06-15 -…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# learned-rules · 卡中台 — 知识库边界

## 定义
卡中台 — 知识库边界 LR-006 - 规则 ：知识库只记录系统现有事实（"是什么"），不记录需求/PRD中的计划变更（"要变成什么"）。需求上线落地变为系统事实后，再通过 /harvest 沉淀。 - 置信度 ：confirmed - 来源 ：历史知识访谈 session PM明确指示 2026-06-15 -…

## 结构
#### 卡中台 — 知识库边界

##### LR-006
- **规则**：知识库只记录系统现有事实（"是什么"），不记录需求/PRD中的计划变更（"要变成什么"）。需求上线落地变为系统事实后，再通过 /harvest 沉淀。
- **置信度**：confirmed
- **来源**：历史知识访谈 session PM明确指示 2026-06-15
- **适用范围**：所有知识库写入操作（/distill、/intake、/learn、/harvest 等；历史访谈材料按 /intake 或 /distill 路由）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/learned-rules.md#卡中台 — 知识库边界` |

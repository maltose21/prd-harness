---
schema_version: 1
id: CARDPLATFORMCONSTITUTION-RULE-003
type: business-rule
title: card-platform-constitution · 接口迭代…
domain: card-platform-constitution
tags:
- 接口迭代原则
- card-platform-constitution
- card-platform-constitution:接口迭代原则
summary: 接口迭代原则 5. 接口切换一刀切 — 接口迭代不保留旧逻辑作为降级方案。前端通过组件层面控制切换节奏。[来源:PM确认 PRD-2026-001 Round1] 6. 复用已有通道 — 调用外部系统走已有 JSF/MQ 通道，不另建新通道。[来源:代码库分析]
confidence: tentative
source_refs:
- knowledge/domain/card-platform-constitution.md#接口迭代原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: card-platform-constitution:接口迭代原则
  legacy_type: section
  legacy_path: domain/card-platform-constitution.md
  legacy_line: 17
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 接口迭代原则
  conclusion: 接口迭代原则 5. 接口切换一刀切 — 接口迭代不保留旧逻辑作为降级方案。前端通过组件层面控制切换节奏。[来源:PM确认 PRD-2026-001 Round1] 6. 复用已有通道 — 调用外部系统走已有 JSF/MQ
    通道，不另建新通道。[来源:代码库分析]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# card-platform-constitution · 接口迭代…

## 定义
接口迭代原则 5. 接口切换一刀切 — 接口迭代不保留旧逻辑作为降级方案。前端通过组件层面控制切换节奏。[来源:PM确认 PRD-2026-001 Round1] 6. 复用已有通道 — 调用外部系统走已有 JSF/MQ 通道，不另建新通道。[来源:代码库分析]

## 结构
#### 接口迭代原则

5. **接口切换一刀切** — 接口迭代不保留旧逻辑作为降级方案。前端通过组件层面控制切换节奏。[来源:PM确认 PRD-2026-001 Round1]

6. **复用已有通道** — 调用外部系统走已有 JSF/MQ 通道，不另建新通道。[来源:代码库分析]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/card-platform-constitution.md#接口迭代原则` |

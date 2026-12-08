---
schema_version: 1
id: CARDPLATFORMCONSTITUTION-RULE-002
type: business-rule
title: card-platform-constitution · 业务判断…
domain: card-platform-constitution
tags:
- 业务判断原则
- card-platform-constitution
- card-platform-constitution:业务判断原则
summary: 业务判断原则 3. 入会判断按单卡独立 — "需要入会"按单张卡独立判断（cardTypeCode=2 或 submemberinfo有值），不做店铺维度聚合。过滤出需入会的卡再进行下一步。[来源:PM确认 PRD-2026-001
  Round1] 4. 多卡选优兜底取活动ID最大 — 赠金/本金比例相同时，兜底规则…
confidence: tentative
source_refs:
- knowledge/domain/card-platform-constitution.md#业务判断原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: card-platform-constitution:业务判断原则
  legacy_type: section
  legacy_path: domain/card-platform-constitution.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务判断原则
  conclusion: 业务判断原则 3. 入会判断按单卡独立 — "需要入会"按单张卡独立判断（cardTypeCode=2 或 submemberinfo有值），不做店铺维度聚合。过滤出需入会的卡再进行下一步。[来源:PM确认 PRD-2026-001
    Round1] 4. 多卡选优兜底取活动ID最大 — 赠金/本金比例相同时，兜底规则…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# card-platform-constitution · 业务判断…

## 定义
业务判断原则 3. 入会判断按单卡独立 — "需要入会"按单张卡独立判断（cardTypeCode=2 或 submemberinfo有值），不做店铺维度聚合。过滤出需入会的卡再进行下一步。[来源:PM确认 PRD-2026-001 Round1] 4. 多卡选优兜底取活动ID最大 — 赠金/本金比例相同时，兜底规则…

## 结构
#### 业务判断原则

3. **入会判断按单卡独立** — "需要入会"按单张卡独立判断（cardTypeCode=2 或 submemberinfo有值），不做店铺维度聚合。过滤出需入会的卡再进行下一步。[来源:PM确认 PRD-2026-001 Round1]

4. **多卡选优兜底取活动ID最大** — 赠金/本金比例相同时，兜底规则为取活动ID最大的卡（最近创建的活动）。[来源:PM确认 PRD-2026-001 Round1]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/card-platform-constitution.md#业务判断原则` |

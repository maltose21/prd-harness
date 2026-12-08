---
schema_version: 1
id: FINANCE-RULE-668
type: business-rule
title: thinking-model-checklist · 轴2 ove…
domain: finance
tags:
- thinking-model-checklist
- 轴2 overlay 叠加（不单独评级，
- finance
- finance:thinking-model-checklist.md#轴2 overlay 叠加（不单独评级，叠加到上面主类型）
summary: 轴2 overlay 叠加（不单独评级，叠加到上面主类型）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#轴2 overlay 叠加（不单独评级，叠加到上面主类型）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#轴2 overlay 叠加（不单独评级，叠加到上面主类型）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 99
  legacy_end_line: 108
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 轴2 overlay 叠加（不单独评级，叠加到上面主类型）
  conclusion: 轴2 overlay 叠加（不单独评级，叠加到上面主类型）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 轴2 ove…

## 定义
轴2 overlay 叠加（不单独评级，叠加到上面主类型）

## 结构
##### 轴2 overlay 叠加（不单独评级，叠加到上面主类型）
- 新增能力 → 额外要求 M16复用精确 + VT1类型差异矩阵（缺则降一档）
- 迁移/分工（含 jd-sep↔fin-point-mall）→ 额外要求 M8新旧对照完整 + M11依赖表 + M12显式不变（缺则降一档）
- 策略变更 → 额外要求 M8新旧对照（共存/替代/AB必填）（缺则降一档）

**逆向专项（任意类型含"退/取消/回滚"）**：必过 CN5 逆向辨别闸（6种退语义对号），缺则直接判 C 级（越界风险）。
**多类型叠加**：一个功能点命中多类型时，A级锚点取**并集**（spines §四规则）。

**降级条件**：同一PRD内同一规则多次描述矛盾时自动降一档。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#轴2 overlay 叠加（不单独评级，叠加到上面主类型）` |

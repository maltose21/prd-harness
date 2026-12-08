---
schema_version: 1
id: FINANCE-RULE-699
type: business-rule
title: 'writer-step-checklist · Step 1: 定…'
domain: finance
tags:
- writer-step-checklist
- 'Step 1: 定骨架'
- finance
- 'finance:writer-step-checklist.md#Step 1: 定骨架'
summary: 'Step 1: 定骨架'
confidence: tentative
source_refs:
- 'domains/finance/knowledge/writer-step-checklist.md#Step 1: 定骨架'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'finance:writer-step-checklist.md#Step 1: 定骨架'
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 19
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'Step 1: 定骨架'
  conclusion: 'Step 1: 定骨架'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · Step 1: 定…

## 定义
Step 1: 定骨架

## 结构
#### Step 1: 定骨架
- □ 按类型选了拆分轴（决策类=场景×人群 / 状态流转类=生命周期或触发来源 / 消费写类=操作枚举 / 展示聚合类=展示位×维度）
- □ 识别了所有调用入口/场景，独立拆分（M1）
- □ 多次调用的各自独立描述了（M2）
- □ 实体生命周期阶段全覆盖（M3，状态流转类必查）
- □ 用户场景写了完整调用链路（非抽象叙事）
- □ 组合矩阵完整（含排除声明）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#Step 1: 定骨架` |

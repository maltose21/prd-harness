---
schema_version: 1
id: FINANCE-RULE-707
type: business-rule
title: 'writer-step-checklist · Step 5: 标…'
domain: finance
tags:
- writer-step-checklist
- 'Step 5: 标协同（含双架构归属）'
- finance
- 'finance:writer-step-checklist.md#Step 5: 标协同（含双架构归属）'
summary: 'Step 5: 标协同（含双架构归属）'
confidence: tentative
source_refs:
- 'domains/finance/knowledge/writer-step-checklist.md#Step 5: 标协同（含双架构归属）'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'finance:writer-step-checklist.md#Step 5: 标协同（含双架构归属）'
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 81
  legacy_end_line: 89
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'Step 5: 标协同（含双架构归属）'
  conclusion: 'Step 5: 标协同（含双架构归属）'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · Step 5: 标…

## 定义
Step 5: 标协同（含双架构归属）

## 结构
#### Step 5: 标协同（含双架构归属）
- □ 每条规则标注了执行系统（M9）
- □ **每个功能点标清落在 jd-sep / fin-point-mall / 两者协作（对照 domains/finance/knowledge/architecture/）**
- □ 输出字段标注了来源（M10）：透传(来源)/加工(公式)
- □ **兑换提单涉运费/免邮/渠道时，下游传标矩阵（TR8-10）：传哪些标、身份×场景→标值、误传后果、历史空值兜底**
- □ 跨系统依赖列出（M11），强/弱+确认状态
- □ 对照 thinking-factors TR1-TR10 逐项确认
- □ 涉及多模块时对照 cross-module-rules（XM-1~）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#Step 5: 标协同（含双架构归属）` |

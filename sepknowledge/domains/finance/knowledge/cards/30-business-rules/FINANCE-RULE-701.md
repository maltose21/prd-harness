---
schema_version: 1
id: FINANCE-RULE-701
type: business-rule
title: writer-step-checklist · 决策类（推荐/屏蔽…
domain: finance
tags:
- writer-step-checklist
- 决策类（推荐/屏蔽/选优）
- finance
- finance:writer-step-checklist.md#决策类（推荐/屏蔽/选优）
summary: 决策类（推荐/屏蔽/选优）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#决策类（推荐/屏蔽/选优）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#决策类（推荐/屏蔽/选优）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 29
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 决策类（推荐/屏蔽/选优）
  conclusion: 决策类（推荐/屏蔽/选优）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · 决策类（推荐/屏蔽…

## 定义
决策类（推荐/屏蔽/选优）

## 结构
##### 决策类（推荐/屏蔽/选优）
- □ 先写"不执行条件"（M4）再写执行逻辑，按维度分类，每条独立成行，OR/AND标注
- □ 检查了反直觉例外（M4a），加粗标注+场景+原因
- □ 条件分支树穷尽（M7），区间数学符号，"超出"显式兜底
- □ 选取四要素（M6）：比什么/方向/**并列（最易漏）**/无匹配；标明变体（比较/级联/顺序）
- □ 计算三件套（M5）：公式每步+取整方向精度+≥2举例；展示精度vs计算精度
- □ 对照因子：F1屏蔽 / S1-S5选取 / C1-C7计算 / G1-G5分群 / MS1-MS8多策略(含MS7指定价/MS8会员) / P1-P11配置

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#决策类（推荐/屏蔽/选优）` |

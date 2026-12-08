---
schema_version: 1
id: MEALCARD-RULE-016
type: business-rule
title: meal-card · 核心设计原则
domain: meal-card
tags:
- 核心设计原则
- meal-card
- meal-card:核心设计原则
summary: 核心设计原则 代我充/超级月卡全链路不可见 ：[来源:PM口述 2026-06-04] - 结算页不展示为可勾选的卡，自动使用 - "我的卡包"不展示 - 用户不能主动关闭该优惠 - 月卡仅能看到剩余次数
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#核心设计原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:核心设计原则
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 64
  legacy_end_line: 71
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 核心设计原则
  conclusion: 核心设计原则 代我充/超级月卡全链路不可见 ：[来源:PM口述 2026-06-04] - 结算页不展示为可勾选的卡，自动使用 - "我的卡包"不展示 - 用户不能主动关闭该优惠 - 月卡仅能看到剩余次数
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 核心设计原则

## 定义
核心设计原则 代我充/超级月卡全链路不可见 ：[来源:PM口述 2026-06-04] - 结算页不展示为可勾选的卡，自动使用 - "我的卡包"不展示 - 用户不能主动关闭该优惠 - 月卡仅能看到剩余次数

## 结构
#### 核心设计原则

**代我充/超级月卡全链路不可见**：[来源:PM口述 2026-06-04]
- 结算页不展示为可勾选的卡，自动使用
- "我的卡包"不展示
- 用户不能主动关闭该优惠
- 月卡仅能看到剩余次数

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#核心设计原则` |

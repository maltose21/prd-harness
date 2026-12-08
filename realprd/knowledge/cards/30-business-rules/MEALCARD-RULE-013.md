---
schema_version: 1
id: MEALCARD-RULE-013
type: business-rule
title: meal-card · 模块概述
domain: meal-card
tags:
- 模块概述
- meal-card
- meal-card:模块概述
summary: 模块概述 - 职责 ：管理京东饭卡和品牌饭卡的查询、充值、推荐、结算能力，包含直接充、代我充、超级月卡三种模式 - 服务对象 ：外卖门详、购物车、结算页、到手价中台 - 核心特点 ：代我充和超级月卡对用户完全透明，全链路屏蔽卡维度展示，用户只感知"优惠"不感知"卡"
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#模块概述
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:模块概述
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 5
  legacy_end_line: 9
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块概述
  conclusion: 模块概述 - 职责 ：管理京东饭卡和品牌饭卡的查询、充值、推荐、结算能力，包含直接充、代我充、超级月卡三种模式 - 服务对象 ：外卖门详、购物车、结算页、到手价中台 - 核心特点 ：代我充和超级月卡对用户完全透明，全链路屏蔽卡维度展示，用户只感知"优惠"不感知"卡"
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 模块概述

## 定义
模块概述 - 职责 ：管理京东饭卡和品牌饭卡的查询、充值、推荐、结算能力，包含直接充、代我充、超级月卡三种模式 - 服务对象 ：外卖门详、购物车、结算页、到手价中台 - 核心特点 ：代我充和超级月卡对用户完全透明，全链路屏蔽卡维度展示，用户只感知"优惠"不感知"卡"

## 结构
#### 模块概述
- **职责**：管理京东饭卡和品牌饭卡的查询、充值、推荐、结算能力，包含直接充、代我充、超级月卡三种模式
- **服务对象**：外卖门详、购物车、结算页、到手价中台
- **核心特点**：代我充和超级月卡对用户完全透明，全链路屏蔽卡维度展示，用户只感知"优惠"不感知"卡"

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#模块概述` |

---
schema_version: 1
id: MEALCARD-RULE-014
type: business-rule
title: meal-card · 卡类型定义
domain: meal-card
tags:
- 卡类型定义
- meal-card
- meal-card:卡类型定义
summary: 卡类型定义 类型 subType 是否品牌卡 说明 ------ --------- ---------- ------ 京东饭卡（外卖卡） 1084 否 通用外卖品类卡，用户主动充值使用，逻辑与其他品类卡类似 品牌饭卡（外卖品牌卡）
  1089 是 与具体外卖品牌绑定，支持直接充/代我充/超级月卡三种模式 员工饭卡…
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#卡类型定义
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:卡类型定义
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 10
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡类型定义
  conclusion: 卡类型定义 类型 subType 是否品牌卡 说明 ------ --------- ---------- ------ 京东饭卡（外卖卡） 1084 否 通用外卖品类卡，用户主动充值使用，逻辑与其他品类卡类似 品牌饭卡（外卖品牌卡）
    1089 是 与具体外卖品牌绑定，支持直接充/代我充/超级月卡三种模式 员工饭卡…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 卡类型定义

## 定义
卡类型定义 类型 subType 是否品牌卡 说明 ------ --------- ---------- ------ 京东饭卡（外卖卡） 1084 否 通用外卖品类卡，用户主动充值使用，逻辑与其他品类卡类似 品牌饭卡（外卖品牌卡） 1089 是 与具体外卖品牌绑定，支持直接充/代我充/超级月卡三种模式 员工饭卡…

## 结构
#### 卡类型定义

| 类型 | subType | 是否品牌卡 | 说明 |
|------|---------|----------|------|
| 京东饭卡（外卖卡） | 1084 | 否 | 通用外卖品类卡，用户主动充值使用，逻辑与其他品类卡类似 |
| 品牌饭卡（外卖品牌卡） | 1089 | 是 | 与具体外卖品牌绑定，支持直接充/代我充/超级月卡三种模式 |
| 员工饭卡 | 1090 | 否 | 企业员工福利场景 |
| 企业B饭卡 | 1091 | 否 | 企业B端场景 |

[来源:PM口述 2026-06-04]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#卡类型定义` |

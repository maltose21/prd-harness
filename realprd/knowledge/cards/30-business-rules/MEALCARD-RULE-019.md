---
schema_version: 1
id: MEALCARD-RULE-019
type: business-rule
title: meal-card · 推荐场景（品牌饭卡相关）
domain: meal-card
tags:
- 推荐场景
- 品牌饭卡相关
- meal-card
- meal-card:推荐场景（品牌饭卡相关）
summary: 推荐场景（品牌饭卡相关） 完整场景枚举见 knowledge/core/meal-card.md 门详、购物车、商详/到手价、结算等触点均支持品牌饭卡和超级月卡推荐。[来源:PM口述 2026-06-04] 品牌饭卡推荐在不同触点走不同策略模式，月卡场景有多个策略变体（标准推荐/提单校验/查询+推荐组合/严选/月卡购…
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#推荐场景（品牌饭卡相关）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:推荐场景（品牌饭卡相关）
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 106
  legacy_end_line: 117
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 推荐场景（品牌饭卡相关）
  conclusion: 推荐场景（品牌饭卡相关） 完整场景枚举见 knowledge/core/meal-card.md 门详、购物车、商详/到手价、结算等触点均支持品牌饭卡和超级月卡推荐。[来源:PM口述 2026-06-04] 品牌饭卡推荐在不同触点走不同策略模式，月卡场景有多个策略变体（标准推荐/提单校验/查询+推荐组合/严选/月卡购…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 推荐场景（品牌饭卡相关）

## 定义
推荐场景（品牌饭卡相关） 完整场景枚举见 knowledge/core/meal-card.md 门详、购物车、商详/到手价、结算等触点均支持品牌饭卡和超级月卡推荐。[来源:PM口述 2026-06-04] 品牌饭卡推荐在不同触点走不同策略模式，月卡场景有多个策略变体（标准推荐/提单校验/查询+推荐组合/严选/月卡购…

## 结构
#### 推荐场景（品牌饭卡相关）

> 完整场景枚举见 knowledge/core/meal-card.md

门详、购物车、商详/到手价、结算等触点均支持品牌饭卡和超级月卡推荐。[来源:PM口述 2026-06-04]

品牌饭卡推荐在不同触点走不同策略模式，月卡场景有多个策略变体（标准推荐/提单校验/查询+推荐组合/严选/月卡购物卡推荐），不是单一模式。[来源:core/meal-card.md 代码分析]

到手价计算（推荐充值+计算到手价）是品牌饭卡独有能力，其他卡种不支持。[来源:core/meal-card.md]

结算即买即用场景中，超级月卡代我充在单门店时直接返回充值结果。[来源:core/meal-card.md]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#推荐场景（品牌饭卡相关）` |

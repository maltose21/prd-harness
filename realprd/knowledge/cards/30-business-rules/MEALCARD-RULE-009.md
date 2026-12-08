---
schema_version: 1
id: MEALCARD-RULE-009
type: business-rule
title: meal-card · 8. 充值推荐场景枚举（饭卡/月卡相关触点）
domain: meal-card
tags:
- '8.'
- 充值推荐场景枚举
- 饭卡
- 月卡相关触点
- meal-card
- meal-card:8. 充值推荐场景枚举（饭卡/月卡相关触点）
summary: 8. 充值推荐场景枚举（饭卡/月卡相关触点） [core:代码分析 ExportRecommendRechargeBizSceneEnum.java 行19-50] code 说明 卡域 ------ ------ ------
  mealBrandRechargeInfoRecommendFromShop 门详推荐品…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#8. 充值推荐场景枚举（饭卡/月卡相关触点）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:8. 充值推荐场景枚举（饭卡/月卡相关触点）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 473
  legacy_end_line: 497
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8. 充值推荐场景枚举（饭卡/月卡相关触点）
  conclusion: 8. 充值推荐场景枚举（饭卡/月卡相关触点） [core:代码分析 ExportRecommendRechargeBizSceneEnum.java 行19-50] code 说明 卡域 ------ ------
    ------ mealBrandRechargeInfoRecommendFromShop 门详推荐品…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 8. 充值推荐场景枚举（饭卡/月卡相关触点）

## 定义
8. 充值推荐场景枚举（饭卡/月卡相关触点） [core:代码分析 ExportRecommendRechargeBizSceneEnum.java 行19-50] code 说明 卡域 ------ ------ ------ mealBrandRechargeInfoRecommendFromShop 门详推荐品…

## 结构
#### 8. 充值推荐场景枚举（饭卡/月卡相关触点）

[core:代码分析 ExportRecommendRechargeBizSceneEnum.java 行19-50]

| code | 说明 | 卡域 |
|------|------|------|
| mealBrandRechargeInfoRecommendFromShop | 门详推荐品牌饭卡充值档位(并模拟试算) | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromCart | 购物车推荐品牌饭卡充值档位(并模拟试算) | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromCart2DSJ | 购物车未勾选状态推荐充值档位(并返回推卡结果)计算到手价 | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromPDP2DSJ | 商详推荐充值档位(并返回推卡结果)计算到手价 | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromDSJ | 到手价推荐充值档位(并返回推卡结果)计算到手价 | 品牌饭卡 |
| checkOutWithRechargeShoppingCardV3 | 结算即买即用(购物卡-品牌饭卡)V3 | 品牌饭卡 |
| mealBrandMonthlyRechargeInfoRecommendFromShop | 门详推荐超级月卡充值(并模拟试算) | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromCart | 购物车推荐超级月卡(并模拟试算) | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromCart2DSJ | 购物车未勾选状态推荐超级月卡(并返回推卡结果)计算到手价 | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromPDP2DSJ | 商详推荐超级月卡(并返回推卡结果)计算到手价 | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromDSJ | 到手价推荐超级月卡(并返回推卡结果)计算到手价 | 月卡 |
| checkOutWithRechargeMonthlyBrandMealCard | 结算即买即用(超级月卡代我充，单门店返回直接充) | 月卡 |

> 场景值 `bizSceneCode` 决定加载哪套 `RecommendRechargeBizSceneConfig`（ducc），从而决定支持的活动类型集、是否混合推荐(monthlyBrandMealCardMixRecommend)、是否允许零待支付(allowPayAmountZero)等开关。

**场景→策略类路由机制** [core:代码分析 RecommendRechargeInfoService.getRecommendInfoStrategy 行105-115]：入口按 `bizSceneCode` 从 DUCC `RecommendRechargeBizSceneStrategyConfig` 取该场景配置的策略 bean 名；`justCheck = (rechargeStepInfoVos 非空 || monthlyCardRecommendCheckVo 非空 || mode==RECOMMEND_MODE_SUBMIT_CHECK)` → justCheck 时用配置的 `checkStrategyName`，否则用 `recommendStrategyName`；再 `ApplicationContextUtils.getBean(strategyName)` 反射取策略实例。即 §3 的 4 个 Monthly 策略由"bizSceneCode + 是否提单校验"共同路由，非硬编码分发。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#8. 充值推荐场景枚举（饭卡/月卡相关触点）` |

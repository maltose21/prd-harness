---
schema_version: 1
id: RECOMMENDATION-RULE-006
type: business-rule
title: recommendation · 推档位业务场景码枚举（Expor…
domain: recommendation
tags:
- 推档位业务场景码枚举
- ExportRecommendRechargeBizSceneEnum
- recommendation
- recommendation:推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）
summary: 推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum） bizSceneCode 是路由策略的入参。购物卡/E卡/通用相关 13 个（非月卡），判场景归属时用。 - 结算即买即用： checkOutWithRechargeShoppingCard
  (购物卡)、 ...V2 、…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 79
  legacy_end_line: 88
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）
  conclusion: 推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum） bizSceneCode 是路由策略的入参。购物卡/E卡/通用相关 13 个（非月卡），判场景归属时用。 - 结算即买即用：
    checkOutWithRechargeShoppingCard (购物卡)、 ...V2 、…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 推档位业务场景码枚举（Expor…

## 定义
推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum） bizSceneCode 是路由策略的入参。购物卡/E卡/通用相关 13 个（非月卡），判场景归属时用。 - 结算即买即用： checkOutWithRechargeShoppingCard (购物卡)、 ...V2 、…

## 结构
#### 推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）

> bizSceneCode 是路由策略的入参。购物卡/E卡/通用相关 13 个（非月卡），判场景归属时用。

- 结算即买即用：`checkOutWithRechargeShoppingCard`(购物卡)、`...V2`、`...V3`(品牌饭卡)、`checkOutWithRechargeShoppingCardFromPDP`(商详指定卡进结算)、`checkOutWithRechargeShoppingCardFromJMJY`(即买即用指定卡进结算)、`checkOutWithRechargeECard`(E卡)
- 推荐/展示：`pdpShoppingCardRechargeInfoRecommend`(商详推购物卡档位)、`cartShoppingCardRechargeInfoRecommend`(购物车推档位)、`cardRecommendFromJmjy`(即买即用推荐卡校验档位)、`cardRightRecommendFromDSJ`(到手价卡权益)、`cardMixRecommendFromPDP`(商详混合推荐)、`cardRecommendFromAIShopping`(AI购推购物卡)、`groupRecommendRechargeInfoFromCart`(购物车分组推荐)
- 品牌饭卡到手价类(DSJ)与月卡类场景另计（月卡疑似 meal-card 域，不在本域展开）

[core:代码分析 ExportRecommendRechargeBizSceneEnum.java]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）` |

---
schema_version: 1
id: RECOMMENDATION-RULE-003
type: business-rule
title: recommendation · 推档位前置条件（逐条）
domain: recommendation
tags:
- 推档位前置条件
- 逐条
- recommendation
- recommendation:推档位前置条件（逐条）
summary: 推档位前置条件（逐条） 以 ShoppingCardRechargeInfoStrategy 为准： 1. DUCC场景配置存在 — RecommendRechargeBizSceneConfig 非空且 supportedRechargeActivityTypeSet
  非空 [core:代码 第70-73行] 2.…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#推档位前置条件（逐条）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:推档位前置条件（逐条）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 36
  legacy_end_line: 50
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 推档位前置条件（逐条）
  conclusion: 推档位前置条件（逐条） 以 ShoppingCardRechargeInfoStrategy 为准： 1. DUCC场景配置存在 — RecommendRechargeBizSceneConfig 非空且 supportedRechargeActivityTypeSet
    非空 [core:代码 第70-73行] 2.…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 推档位前置条件（逐条）

## 定义
推档位前置条件（逐条） 以 ShoppingCardRechargeInfoStrategy 为准： 1. DUCC场景配置存在 — RecommendRechargeBizSceneConfig 非空且 supportedRechargeActivityTypeSet 非空 [core:代码 第70-73行] 2.…

## 结构
#### 推档位前置条件（逐条）

以 `ShoppingCardRechargeInfoStrategy` 为准：

1. **DUCC场景配置存在** — `RecommendRechargeBizSceneConfig` 非空且 `supportedRechargeActivityTypeSet` 非空 [core:代码 第70-73行]
2. **待支付金额>0** — `param.getOrderExtVo().getPayAmount() > 0`（或配置 allowPayAmountZero=true）[core:代码 第76-79行]
3. **入参屏蔽规则未命中** — QLExpress规则引擎检查支付工具(usePayTools)、支付方式(payWays)、虚拟资产(virtualAssetTypes)、费用项(costItems) [core:代码 RechargeHelper.java 第1367-1400行]
4. **卡类型匹配活动类型** — E卡对应 `ECARD_NORMAL_RECHARGE`(cardType="3", positionCode=32) [core:代码 第90-94行]
5. **未命中B-Pin屏蔽** [core:代码 第96-100行]
6. **SKU可用卡列表非空** — 调礼品卡系统 `queryAllCardsBySkus` [core:代码 第110-117行]
7. **试金石实验分流** — `doDecideCalMode` 决定是否使用算法档位，同时可设置 needValidNewUser=true [core:代码 CommonRechargeInfoServiceImpl 第3281-3337行]
8. **新人标校验**（条件性）— 调 `newUserTagsExport.batchValidUser`（营销标签系统），**卡中台自行调用，非结算传入** [core:代码 + PM纠正 2026-06-11]
9. **查询充值档位** — E卡调 `queryGiftCardPromotionInfo`，购物卡调激励系统 [core:代码]
10. **验资校验** — E卡走 `checkPromotionToken`，购物卡走 `validateHbRule` [core:代码]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#推档位前置条件（逐条）` |

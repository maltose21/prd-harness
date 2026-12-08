---
schema_version: 1
id: MEALCARD-RULE-005
type: business-rule
title: meal-card · 4. 月卡档位查询底层策略（QueryMo…
domain: meal-card
tags:
- '4.'
- 月卡档位查询底层策略
- QueryMonthlyCardRechargeInfoStrategy
- meal-card
- meal-card:4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）
summary: 4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy） [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java doBusiness
  行55-81] 位于 strategy/shopcard 包，是月卡档位的 实际数据来…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 372
  legacy_end_line: 394
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）
  conclusion: 4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy） [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java doBusiness
    行55-81] 位于 strategy/shopcard 包，是月卡档位的 实际数据来…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 4. 月卡档位查询底层策略（QueryMo…

## 定义
4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy） [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java doBusiness 行55-81] 位于 strategy/shopcard 包，是月卡档位的 实际数据来…

## 结构
#### 4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）

[core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java doBusiness 行55-81]

位于 `strategy/shopcard` 包，是月卡档位的**实际数据来源**（被 §3 各策略并发调用）。`getStrategyName()="queryMonthlyCardRechargeInfoStrategy"`（MethodConstants.API_METHOD_QUERY_RECHARGE_INFO_MONTHLY_CARD），降级开关 `!metaData.isQueryMonthlyCardRechargeInfoSwitch()`。

流程：
1. 过滤 `type==MONTHLY_CARD(4)` 的查询参数，空→空结果（行59-66）
2. `getMonthlyCardRulesReqDTO` 构造请求（行146-174）：pin、`subType=monthlyParams[0].subType`、用户信息(flagInfo/scoreMemberLevel/tags/userLevel)、四级地址(province/city/county/town)、`extMap=riskInfoVo.riskExtMap`；若 `BLOCK_MONTHLY_RECHARGE_COUPON_QUERY=true` → `functionShieldLabel` 加 `"act"`（**屏蔽券查询**）
3. 调 `mealCardSoaService.queryMonthlyCardRules`（即 §1.2 RPC）
4. 结果 null / `!isFinish` / data null / **`!isShowMonthlyCard`** / `monthlyCardRulesVoList` 空 → 返回空（行75-77）
5. `getRechargeInfoVo` 转换（行83-115）：`type=MONTHLY_CARD(4)`、`subType=reqDTO.subType`。逐条规则映射为 `RechargePriceInfo`：
   - `rechargePriceId=uuid`、`rechargeAmount=monthlyCardPrice`、`skuId=monthlyCardSkuId`、`originalPrice=monthlyCardOriginalPrice`、`rechargeLimit=couponNum`（券包数量）、`validityPeriodDays`
   - 券列表 `couponVOList` → `orderGiftInfos`（buildOrderGiftInfo 行117-144：type=BONUS_COUPON_GROUP(2,优惠券)、stepId=batchId、prizeType=2，extMap 含券 name/value/other/num/style/benefitTip/batchIdList/ext）
   - extMap：`ESTIMATED_SAVE_AMOUNT`(预计省)、`COUPON_MAX_DISCOUNT`(券最大优惠)、`MONTHLY_CARD_IMG`(月卡图)、`MONTHLY_CARD_TOP_NAME`(顶部名称)、`MONTHLY_CARD_MID_INFO_LIST`(中部信息列表，JSON)、`MONTHLY_CARD_BOTTOM_BENEFIT`(底部权益文案)、`MONTHLY_CARD_USER_IDENTITY`(用户身份)、`MONTHLY_USER_TAG`(月卡用户标签)、`MONTHLY_CARD_COUPON_RIGHTS_TYPE_SORT_VALUE`(权益类型排序值) [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java 行104-113 快照43de5317c新增]
   - 券级 extMap（buildOrderGiftInfo）新增：`MONTHLY_CARD_COUPON_RIGHTS_TYPE`(权益类型)、`MONTHLY_CARD_COUPON_RIGHTS_TYPE_SORT_VALUE`(权益类型排序值)、`MONTHLY_CARD_TOP_NAME`、`MONTHLY_CARD_MID_INFO_LIST`、`MONTHLY_CARD_BOTTOM_BENEFIT` [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java 行146-157 快照43de5317c新增]

> 2026-07 新增：月卡规则(MonthlyCardRulesDTO)与券(MonthlyCardCouponDTO)扩充了一批**端上展示字段**——顶部名称、中部信息列表、底部权益、用户身份、月卡用户标签、权益类型及其排序值，均透传到 extMap 供端上渲染。属展示能力增强，无业务逻辑变更。[core:代码分析 MonthlyCardRulesDTO.java / MonthlyCardCouponDTO.java 快照43de5317c]

> 月卡档位本质是"券包"：rechargeLimit 实为券包数量(couponNum)，价格为 monthlyCardPrice，权益以优惠券(couponVOList)形式承载。`showMonthlyCard=false` 时整体不展示月卡。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）` |

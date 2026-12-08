---
schema_version: 1
id: RECHARGE-RULE-004
type: business-rule
title: recharge · 4. 策略路由体系
domain: recharge
tags:
- '4.'
- 策略路由体系
- recharge
- recharge:4. 策略路由体系
summary: 4. 策略路由体系 两级路由： 1. API 层 ：按卡类型+方法名定位策略 Bean（充值下单走 SubmitGiftCardRechargeStrategy）。 [core:代码分析 SubmitVirtualCardRechargeService.java
  doBusiness 46] 2. 服务层 ：策略内按…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#4. 策略路由体系
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:4. 策略路由体系
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 103
  legacy_end_line: 121
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 策略路由体系
  conclusion: 4. 策略路由体系 两级路由： 1. API 层 ：按卡类型+方法名定位策略 Bean（充值下单走 SubmitGiftCardRechargeStrategy）。 [core:代码分析 SubmitVirtualCardRechargeService.java
    doBusiness 46] 2. 服务层 ：策略内按…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 4. 策略路由体系

## 定义
4. 策略路由体系 两级路由： 1. API 层 ：按卡类型+方法名定位策略 Bean（充值下单走 SubmitGiftCardRechargeStrategy）。 [core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 46] 2. 服务层 ：策略内按…

## 结构
#### 4. 策略路由体系

两级路由：
1. **API 层**：按卡类型+方法名定位策略 Bean（充值下单走 SubmitGiftCardRechargeStrategy）。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 46]`
2. **服务层**：策略内按活动类型路由到具体 RechargeService。`[core:代码分析 RechargePipLineUtils.java getRechargeServiceByActivityType 56-63]`
   - 活动类型 ∈ `RECHARGE_FULFILL_ACTIVITY_SET` → `CommonCompleteRechargeServiceImpl`（履约链路）
   - 否则 → `CommonSubmitRechargeServiceImpl`（下单链路）
   - `RECHARGE_FULFILL_ACTIVITY_SET` = {外卖卡转赠-履约、外卖卡转赠-退回、外卖品牌卡转赠-退回、外卖品牌卡转赠-履约}。`[core:代码分析 RechargeActivityTypeEnum.java RECHARGE_FULFILL_ACTIVITY_SET 422]`

##### 4.1 提单档位校验 checkRechargeInfo（DUCC 门控，落库前）

提交主流程在落库前有一道 DUCC 门控的档位反查校验，防止上游传入与配置不符的错档位。`[core:代码分析 SubmitGiftCardRechargeStrategy.java checkRechargeInfo/isSubmitRechargePriceAmountMatch/isOrderGiftInfosMatch 220]`

- **双开关都开才校验**：`submitCheckRechargeInfoSwitch`（默认 **false**）且 extMap 带功能标 `FUNCTION_MARK_CHECK_RECHARGE_INFO_ON_SUBMIT`，两者同时满足才执行校验，否则直接放过。
- **跳过条件**：月卡 / 余额转赠类型跳过整段；自定义档位（rechargePriceType=2）跳过金额比对。
- **校验动作**：反查激励/礼品卡档位（queryGiftCardRechargeInfoStrategy / queryGiftCardPromotionInfoStrategy）→ 按 activityId 匹配活动 → 比对本金 rechargeAmount、赠金 totalGiftAmount、信用充服务费（另比 supportCreditRecharge + creditRechargeFee）、赠品明细 orderGiftInfos（stepId | amount | type 三元组 multiset 比较）。
- **不匹配后果**：任一项不匹配 → 出参 subCode=4001「校验档位信息失败」，直接 FAIL。
- 走礼品卡查档位的白名单为 `rechargeSupportCardList`；走促销（E卡）查档位的白名单为 `rechargeECardSupportCardList`（见第14节配置）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#4. 策略路由体系` |

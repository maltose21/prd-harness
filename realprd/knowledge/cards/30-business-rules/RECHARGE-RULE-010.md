---
schema_version: 1
id: RECHARGE-RULE-010
type: business-rule
title: recharge · 10. 活动类型枚举（RechargeAct…
domain: recharge
tags:
- '10.'
- 活动类型枚举
- RechargeActivityTypeEnum
- recharge
- recharge:10. 活动类型枚举（RechargeActivityTypeEnum）
summary: 10. 活动类型枚举（RechargeActivityTypeEnum） 每个枚举 = 卡类型 × 充值方式 的组合，并携带激励/礼品卡下单所需的编码及"支持的操作类型集合"。全量共 42 种（2026-11 新增 42 小金库充超市卡）。
  [core:代码分析 RechargeActivityTypeEnum.ja…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#10. 活动类型枚举（RechargeActivityTypeEnum）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:10. 活动类型枚举（RechargeActivityTypeEnum）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 226
  legacy_end_line: 292
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 10. 活动类型枚举（RechargeActivityTypeEnum）
  conclusion: 10. 活动类型枚举（RechargeActivityTypeEnum） 每个枚举 = 卡类型 × 充值方式 的组合，并携带激励/礼品卡下单所需的编码及"支持的操作类型集合"。全量共 42 种（2026-11 新增
    42 小金库充超市卡）。 [core:代码分析 RechargeActivityTypeEnum.ja…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 10. 活动类型枚举（RechargeAct…

## 定义
10. 活动类型枚举（RechargeActivityTypeEnum） 每个枚举 = 卡类型 × 充值方式 的组合，并携带激励/礼品卡下单所需的编码及"支持的操作类型集合"。全量共 42 种（2026-11 新增 42 小金库充超市卡）。 [core:代码分析 RechargeActivityTypeEnum.ja…

## 结构
#### 10. 活动类型枚举（RechargeActivityTypeEnum）

每个枚举 = 卡类型 × 充值方式 的组合，并携带激励/礼品卡下单所需的编码及"支持的操作类型集合"。全量共 42 种（2026-11 新增 #42 小金库充超市卡）。`[core:代码分析 RechargeActivityTypeEnum.java 16-339；310-316 新增]`

枚举字段含义：code（唯一标识）、positionCode（激励 position）、actCode（激励 actType）、cardTypeCode（激励卡类型）、orderTypeCode（礼品卡 RechargeType）、orderChannel/orderBusiness（礼品卡下单渠道/业务）、cardType（礼品卡品类id如1081/1082/1084/1089）、riskSceneType（风控场景）、businessType（品类组）、supportedOperateTypes（支持的操作集合）。`[core:代码分析 RechargeActivityTypeEnum.java 342-446]`

全量活动类型（42 个，字段：code / position 激励position / act 激励actType / 描述 / cardType 礼品卡子类型subTypeId）`[core:代码分析 RechargeActivityTypeEnum.java 16-338；310-316 新增]`：

| # | 枚举 | code | position | act | 描述 | cardType |
|---|---|---|---|---|---|---|
|1|MARKET_NORMAL_RECHARGE|mktNormalRecharge|1|1|超市卡普通充值(只查不充)|1081|
|2|MARKET_PRESENT_RECHARGE|mktPresentRecharge|1|5|超市卡送礼|1081|
|3|FASHION_NORMAL_RECHARGE|fashionNormalRecharge|5|17|时尚卡-普通充值|1082|
|4|FASHION_PRESENT_RECHARGE|fashionPresentRecharge|5|17|时尚卡-送礼|1082|
|5|FASHION_TRANSFER_RECHARGE|fashionTransferRecharge|5|17|时尚卡转时尚卡|1082|
|6|MEAL_CARD_NORMAL_RECHARGE|mealCardNormalRecharge|8|18|外卖卡普通充值|1084|
|7|MEAL_CARD_PRESENT_RECHARGE|mealCardPresentRecharge|8|18|外卖卡-送礼|1084|
|8|AUTO_MEAL_CARD_NORMAL_RECHARGE|autoMealCardNormalRecharge|8|18|周期-外卖卡普通充值|1084|
|9|AUTO_MEAL_CARD_PRESENT_RECHARGE|autoMealCardPresentRecharge|8|18|周期-外卖卡-送礼|1084|
|10|JKK_NORMAL_RECHARGE|healthNormalRecharge|9|19|健康卡普通充值|1085|
|11|JKK_CARD_PRESENT_RECHARGE|healthPresentRecharge|9|19|健康卡送礼|1085|
|12|JZK_NORMAL_RECHARGE|decorationNormalRecharge|11|20|家装卡普通充值|1086|
|13|MEAL_BRAND_CARD_NORMAL_RECHARGE|mealBrandCardNormalRecharge|8|18|外卖品牌卡普通充值|1089|
|14|MEAL_BRAND_CARD_PRESENT_RECHARGE|mealBrandCardPresentRecharge|8|18|外卖品牌卡送礼充值|1089|
|15|E2G_TRANSFER_RECHARGE|expansionTransferRecharge|-1|-1|全部膨胀金转时尚卡（需单独处理）|null|
|16|JKK2G_TRANSFER_RECHARGE|healthExpansionTransferRecharge|10|19|膨胀金(健康卡)转礼品卡|1085|
|17|JZK2G_TRANSFER_RECHARGE|decorationExpansionTransferRecharge|12|20|膨胀金(家装卡)转礼品卡|1086|
|18|SHK2G_TRANSFER_RECHARGE|fashionExpansionTransferRecharge|6|17|膨胀金(时尚卡)转时尚卡|1082|
|19|MEAL_CARD_TRANSFER_PRESENT_RECHARGE|mealCardTransferPresentRecharge|8|18|外卖卡-转赠|1084|
|20|BOOK_CARD_NORMAL_RECHARGE|bookCardNormalRecharge|13|21|图书卡-普通充值|1087|
|21|BOOK2G_TRANSFER_RECHARGE|bookExpansionTransferRecharge|14|21|膨胀金(图书卡)转礼品卡|1087|
|22|JKK_MEMBER_NORMAL_RECHARGE|healthMemberNormalRecharge|9|19|健康卡-品牌卡普通充值|1088|
|23|MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL|mealCardTransferPresentRechargeFulfill|8|18|外卖卡-转赠-履约|1084|
|24|MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN|mealCardTransferPresentRechargeReturn|8|18|外卖卡-转赠-退回|1084|
|25|MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE|mealBrandCardTransferPresentRecharge|8|18|外卖品牌卡-转赠|1089|
|26|MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL|mealBrandCardTransferPresentRechargeFulfill|8|18|外卖品牌卡-转赠-履约|1089|
|27|MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN|mealBrandCardTransferPresentRechargeReturn|8|18|外卖品牌卡-转赠-退回|1089|
|28|FASHION_PRESENT_RECHARGE_V2|fashionPresentRechargeV2|5|17|时尚卡-送礼(下沉送礼系统版)|1082|
|29|BOOK_CARD_PRESENT_RECHARGE|bookCardPresentRecharge|13|21|图书卡送礼|1087|
|30|MEAL_BRAND_CARD_CREDIT_RECHARGE|mealBrandCardCreditRecharge|8|18|外卖品牌卡信用充|1089|
|31|JKK_MEMBER_CARD_PRESENT_RECHARGE|healthMemberPresentRecharge|9|19|健康品牌卡送礼|1088|
|32|JZK_CARD_PRESENT_RECHARGE|decorationPresentRecharge|11|20|家装卡送礼|1086|
|33|MARKET_NORMAL_RECHARGE_V2|mktNormalRechargeV2|15|1|超市卡普通充值(只查不充)|1081|
|34|MARKET_PRESENT_RECHARGE_V2|mktPresentRechargeV2|15|5|超市卡送礼|1081|
|35|MARKET_PRO_TRANSFER_RECHARGE|marketProTransferRecharge|16|5|超市卡pro转充超市卡|1081|
|36|MONTHLY_CARD_RECHARGE|monthlyCardRecharge|-1|-1|月卡权益包充值下单|""（空）|
|37|SHOPPING_CARD_REFUND_GIVE|shoppingCardRefundGive|31|null|购物卡退款转充E卡|""（空）|
|38|ECARD_NORMAL_RECHARGE|ecardNormalRecharge|32|null|E卡即买即用|3|
|39|MARKET_NORMAL_RECHARGE_JMJY|mktNormalRechargeJmjy|3|5|超市卡普通充值(即买即用推荐)|1081|
|40|MARKET_NORMAL_RECHARGE_CARD_RIGHT|mktNormalRechargeCardRight|7|5|超市卡普通充值(商详卡权益)|1081|
|41|ECARD_NORMAL_RECHARGE_FOR_CART|ecardNormalRechargeForCart|4|1|E卡购物车推荐|3|
|42|CASHBOX_MARKET_RECHARGE|cashboxMarketRecharge|17|5|小金库充超市卡|1081|

#42 小金库充超市卡（2026-11 新增）：orderChannel= SUPER_MARKET_XJK、orderBusiness=7、orderTypeCode=16、riskSceneType=1、businessType=7，支持预占 5 件套（与超市卡普通充值同型）。对外 JSF 枚举同步新增 cashboxMarketRecharge（"小金库转充超市卡"）。`[core:代码分析 2026-11 RechargeActivityTypeEnum.java:310-316; ExportRechargeActivityTypeEnum.java:43]`
⚠️ 三档定性提示：该枚举为预埋路由项——全仓 grep 仅枚举定义处引用，无生产调用点。BRD 提『小金库充超市卡』时现状是"已有枚举待接"而非真新增。

supportedOperateTypes 差异要点：大部分普通/送礼类=预占5件套{PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG}；膨胀金转类(16/17/18/21)=含 FREEZE/UNFREEZE 的6件套(无 GET_URL)；转赠类(19/25)={CHECK_AND_CONSUME_HONGBAO, CORRECT_HONGBAO, ORDER, ROLLBACK_GIFTCARD}；履约/退回类(23/24/26/27)={APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK}；月卡(36)={ORDER, GET_URL}(无预占无红包)；只查不充类(1/33)/E卡类(37/38/41)/JMJY(39)的 supportedOperateTypes 为空集或 null。

关键集合 `[core:代码分析 RechargeActivityTypeEnum.java 409-427]`：
- `EXPANSION_TRANSFER_TYPE_LIST`：时尚/健康/家装/图书卡的膨胀金转礼品卡 code 列表（提交校验时被拒绝，需走单独转充入口）
- `BALANCE_TRANSFER_TYPE_SET`：外卖卡/外卖品牌卡的转赠相关类型（免 activityId、走红包明细校验）
- `RECHARGE_FULFILL_ACTIVITY_SET`：路由到履约链路的类型

入参校验差异（checkParam）`[core:代码分析 SubmitGiftCardRechargeStrategy.java checkParam 104-146]`：
- 月卡：rechargePriceInfoParam 及 originalPrice/rechargeAmount/rechargeLimit/rechargePriceId/skuId/validityPeriodDays 全部必填
- 非月卡：memberId 必填；非转赠类型须 activityId；活动类型不能属于 EXPANSION_TRANSFER_TYPE_LIST；时尚卡转卡须 rechargeSourceVo；totalGiftAmount>0 时转赠类型须 transferSubPropertyDetailVOS、其余须 orderGiftInfos；信用充须 creditRechargeFee>0

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#10. 活动类型枚举（RechargeActivityTypeEnum）` |

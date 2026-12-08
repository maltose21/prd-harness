---
schema_version: 1
id: MEALCARD-RULE-003
type: business-rule
title: meal-card · 2. 充值活动类型枚举映射（Recharg…
domain: meal-card
tags:
- '2.'
- 充值活动类型枚举映射
- RechargeActivityTypeEnum
- meal-card
- meal-card:2. 充值活动类型枚举映射（RechargeActivityTypeEnum）
summary: 2. 充值活动类型枚举映射（RechargeActivityTypeEnum） [core:代码分析 RechargeActivityTypeEnum.java 行16-339] 构造参数顺序（行429-446）： (code,
  positionCode[激励position], actCode[激励actType]…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#2. 充值活动类型枚举映射（RechargeActivityTypeEnum）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:2. 充值活动类型枚举映射（RechargeActivityTypeEnum）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 96
  legacy_end_line: 185
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 充值活动类型枚举映射（RechargeActivityTypeEnum）
  conclusion: 2. 充值活动类型枚举映射（RechargeActivityTypeEnum） [core:代码分析 RechargeActivityTypeEnum.java 行16-339] 构造参数顺序（行429-446）：
    (code, positionCode[激励position], actCode[激励actType]…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 2. 充值活动类型枚举映射（Recharg…

## 定义
2. 充值活动类型枚举映射（RechargeActivityTypeEnum） [core:代码分析 RechargeActivityTypeEnum.java 行16-339] 构造参数顺序（行429-446）： (code, positionCode[激励position], actCode[激励actType]…

## 结构
#### 2. 充值活动类型枚举映射（RechargeActivityTypeEnum）

[core:代码分析 RechargeActivityTypeEnum.java 行16-339]

构造参数顺序（行429-446）：`(code, positionCode[激励position], actCode[激励actType], cardTypeCode[激励卡类型 1=品类卡], orderTypeCode[礼品卡下单RechargeType], orderChannel[礼品卡下单Channel], orderBusiness[礼品卡下单Business], des, supportedOperateTypes, cardType[=subTypeId], riskSceneType[礼品卡风控场景], businessType[礼品卡品类组])`

##### 2.1 外卖卡（1084）充值活动

| 枚举 | code | orderType | channel | business | 描述 | 支持操作(supportedOperateTypes) | 行号 |
|------|------|-----------|---------|----------|------|-------------------------------|------|
| MEAL_CARD_NORMAL_RECHARGE | mealCardNormalRecharge | 101 | MEALCARD | 10 | 外卖卡普通充值 | PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG | 57-63 |
| MEAL_CARD_PRESENT_RECHARGE | mealCardPresentRecharge | 102 | MEALCARD | 10 | 外卖卡-送礼 | 同上 | 66-72 |
| AUTO_MEAL_CARD_NORMAL_RECHARGE | autoMealCardNormalRecharge | 103 | MEALCARD | 10 | 周期-外卖卡普通充值 | 同上 | 75-81 |
| AUTO_MEAL_CARD_PRESENT_RECHARGE | autoMealCardPresentRecharge | 104 | MEALCARD | 10 | 周期-外卖卡-送礼 | 同上 | 84-90 |
| MEAL_CARD_TRANSFER_PRESENT_RECHARGE | mealCardTransferPresentRecharge | 109 | MEALCARD | 10 | 外卖卡-转赠 | CHECK_AND_CONSUME_HONGBAO, CORRECT_HONGBAO, ORDER, ROLLBACK_GIFTCARD | 172-177 |
| MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL | mealCardTransferPresentRechargeFulfill | 110 | MEALCARD | 10 | 外卖卡-转赠-履约 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 206-212 |
| MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN | mealCardTransferPresentRechargeReturn | 110 | MEALCARD | 10 | 外卖卡-转赠-退回 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 215-221 |

外卖卡(1084)统一：positionCode=8、actCode=18、cardTypeCode=1（品类卡）、riskSceneType=3、businessType=10。

##### 2.2 外卖品牌卡（1089）充值活动

| 枚举 | code | orderType | channel | business | 描述 | 支持操作 | 行号 |
|------|------|-----------|---------|----------|------|---------|------|
| MEAL_BRAND_CARD_NORMAL_RECHARGE | mealBrandCardNormalRecharge | 101 | MEAL_BRAND_CARD | 15 | 外卖品牌卡普通充值 | PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG | 117-124 |
| MEAL_BRAND_CARD_PRESENT_RECHARGE | mealBrandCardPresentRecharge | 102 | MEAL_BRAND_CARD | 15 | 外卖品牌卡送礼充值 | 同上 | 126-134 |
| MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE | mealBrandCardTransferPresentRecharge | 109 | MEAL_BRAND_CARD | 15 | 外卖品牌卡-转赠 | CHECK_AND_CONSUME_HONGBAO, CORRECT_HONGBAO, ORDER, ROLLBACK_GIFTCARD | 223-231 |
| MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL | mealBrandCardTransferPresentRechargeFulfill | 110 | MEAL_BRAND_CARD | 15 | 外卖品牌卡-转赠-履约 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 232-238 |
| MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN | mealBrandCardTransferPresentRechargeReturn | 110 | MEAL_BRAND_CARD | 15 | 外卖品牌卡-转赠-退回 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 240-246 |
| **MEAL_BRAND_CARD_CREDIT_RECHARGE** | mealBrandCardCreditRecharge | **111** | MEAL_BRAND_CARD | 15 | **外卖品牌卡信用充** | PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG | 265-273 |

外卖品牌卡(1089)统一：positionCode=8、actCode=18、cardTypeCode=2（品牌卡）、riskSceneType=8、businessType=15。

##### 2.3 月卡充值活动

[core:代码分析 RechargeActivityTypeEnum.java MONTHLY_CARD_RECHARGE 行310-314]

| 枚举 | code | position | act | cardTypeCode | orderType | channel | business | 描述 | 支持操作 |
|------|------|----------|-----|--------------|-----------|---------|----------|------|---------|
| MONTHLY_CARD_RECHARGE | monthlyCardRecharge | -1 | -1 | 1 | 102 | "" | PurchaseBusinessEnum.MONTHLY_CARD.getType() | 月卡权益包充值下单 | ORDER, GET_URL |

> position/act=-1，表示月卡不走"激励position/actType"档位查询通道，而是走 §4 的 MealCard SOA 月卡规则查询通道。月卡下单仅支持 ORDER、GET_URL 两个操作（无预占/红包核销）。

##### 2.4 操作类型枚举（RechargeOperateTypeEnm）

[core:代码分析 RechargeOperateTypeEnm.java]

| code | 含义 | 阶段 |
|------|------|------|
| freeze | 冻结 | 充值单前 |
| preAllocate | 预占 | 充值单前 |
| checkAndConsumeHongBao | 校验并核销红包 | 充值单前 |
| cancelPreAllocate | 取消预占 | 充值单前 |
| correctHongBao | 冲正红包 | 充值单前 |
| sendUpdateMsg | 通知激励下单成功 | 下单 |
| order | 下单 | 下单 |
| rollbackGiftCard | 本金回滚 | 回滚 |
| getUrl | 获取充值链接 | 下单 |
| unfreeze | 解冻 | 回滚 |
| applyChargeGiftCard | 申请充值下单 | 履约 |
| transferHongBao | 红包转移 | 履约 |
| sendAwardBack | 回调礼品卡赠金发放信息 | 履约 |
| sendCompleteMsg | 发送履约完成mq | 履约 |

**操作集合差异（按充值味型）**：
- 普通充/送礼/信用充/周期充：预占型 5 操作（preAllocate, cancelPreAllocate, order, getUrl, sendUpdateMsg）
- 转赠（主单）：红包核销型 4 操作（checkAndConsumeHongBao, correctHongBao, order, rollbackGiftCard）—— 用核销/冲正红包替代预占/取消预占
- 转赠-履约/退回：履约型 4 操作（applyChargeGiftCard, transferHongBao, sendCompleteMsg, sendAwardBack）

##### 2.5 静态分类集合

[core:代码分析 RechargeActivityTypeEnum.java 行422-427]
- `RECHARGE_FULFILL_ACTIVITY_SET`（转赠履约/退回集合）= { MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL, MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN, MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN, MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL }
- `BALANCE_TRANSFER_TYPE_SET`（余额转赠集合）= { MEAL_CARD_TRANSFER_PRESENT_RECHARGE, ...FULFILL, ...RETURN, MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE, ...FULFILL, ...RETURN }（6 项，外卖卡+品牌卡的转赠/履约/退回全集）

> 转赠链路是"主单→履约→退回"三段式：转赠下单(109)产生主单，履约(110 fulfill)完成实际充值，超时未收/失败走退回(110 return)。

##### 2.6 周期充值（autoMealCard）机制（代码可见事实）

[core:代码分析 RechargeActivityTypeEnum.java 行75-90]
- 周期充值在本 SDK 中仅体现为两个独立活动类型：AUTO_MEAL_CARD_NORMAL_RECHARGE（orderType=103）、AUTO_MEAL_CARD_PRESENT_RECHARGE（orderType=104）。
- 这两类与对应的普通充(101)/送礼(102)在 position/act/cardType/支持操作上完全一致，**唯一区别是 orderTypeCode（103/104）**——即下单时透传给礼品卡的 RechargeType 不同，由下游按周期单处理。
- 本 SDK 代码内未见周期调度/扣费定时逻辑，周期触发归下游（礼品卡/订单系统），SDK 只负责活动类型映射与下单透传。

[core:代码分析 AutoRechargeInfoVo.java / TransactionTypeEnum.java 快照43de5317c]
- **周期参数结构** `AutoRechargeInfoVo`：`cycleTime`(周期时间)、`cycleType`(周期类型：**1=日 2=周 3=月 4=季 5=年**)、`whatTime`(周期内第几次)。
- **周期交易类型** `TransactionTypeEnum`：正向 103(周期普通充)/104(周期送礼充)/106(周期收礼)；逆向 203/204/206（`giftCardMealAuto*Rf`）。资金类型均 `PRINCINPAL_SHOPPING_CARD_TYPE`。`ExportTransactionTypeEnum` 对外同。即现有库 §2.6 只记 orderType 103/104 的差异，周期参数枚举与周期收礼/逆向交易类型在此补齐。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#2. 充值活动类型枚举映射（RechargeActivityTypeEnum）` |

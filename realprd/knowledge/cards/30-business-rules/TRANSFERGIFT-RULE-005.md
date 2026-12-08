---
schema_version: 1
id: TRANSFERGIFT-RULE-005
type: business-rule
title: transfer-gift · 4. 转赠活动类型枚举（Recha…
domain: transfer-gift
tags:
- '4.'
- 转赠活动类型枚举
- RechargeActivityTypeEnum
- transfer-gift
- transfer-gift:4. 转赠活动类型枚举（RechargeActivityTypeEnum）
summary: 4. 转赠活动类型枚举（RechargeActivityTypeEnum） 转赠相关活动类型（普通转赠 / 履约 / 退回 三态）。 code 是对外标识， orderTypeCode =礼品卡下单 RechargeType，
  cardType /businessType=礼品卡品类， riskSceneType =…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#4. 转赠活动类型枚举（RechargeActivityTypeEnum）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:4. 转赠活动类型枚举（RechargeActivityTypeEnum）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 142
  legacy_end_line: 188
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 转赠活动类型枚举（RechargeActivityTypeEnum）
  conclusion: 4. 转赠活动类型枚举（RechargeActivityTypeEnum） 转赠相关活动类型（普通转赠 / 履约 / 退回 三态）。 code 是对外标识， orderTypeCode =礼品卡下单 RechargeType，
    cardType /businessType=礼品卡品类， riskSceneType =…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 4. 转赠活动类型枚举（Recha…

## 定义
4. 转赠活动类型枚举（RechargeActivityTypeEnum） 转赠相关活动类型（普通转赠 / 履约 / 退回 三态）。 code 是对外标识， orderTypeCode =礼品卡下单 RechargeType， cardType /businessType=礼品卡品类， riskSceneType =…

## 结构
#### 4. 转赠活动类型枚举（RechargeActivityTypeEnum）

转赠相关活动类型（普通转赠 / 履约 / 退回 三态）。`code` 是对外标识，`orderTypeCode`=礼品卡下单 RechargeType，`cardType`/businessType=礼品卡品类，`riskSceneType`=风控场景：

| 枚举 | code | 描述 | orderTypeCode | cardType | 支持的操作类型 |
|------|------|------|:---:|------|------|
| `MEAL_CARD_TRANSFER_PRESENT_RECHARGE` | mealCardTransferPresentRecharge | 外卖卡-转赠（提交） | 109 | MEALCARD | 核销红包/冲正红包/下单/回滚本金 |
| `MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL` | mealCardTransferPresentRechargeFulfill | 外卖卡-转赠-履约 | 110 | MEALCARD | 申请充值/红包转移/发完成消息/回调赠金 |
| `MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN` | mealCardTransferPresentRechargeReturn | 外卖卡-转赠-退回 | 110 | MEALCARD | 申请充值/红包转移/发完成消息/回调赠金 |
| `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE` | mealBrandCardTransferPresentRecharge | 外卖品牌卡-转赠（提交） | 109 | MEAL_BRAND_CARD | 核销红包/冲正红包/下单/回滚本金 |
| `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL` | mealBrandCardTransferPresentRechargeFulfill | 外卖品牌卡-转赠-履约 | 110 | MEAL_BRAND_CARD | 申请充值/红包转移/发完成消息/回调赠金 |
| `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN` | mealBrandCardTransferPresentRechargeReturn | 外卖品牌卡-转赠-退回 | 110 | MEAL_BRAND_CARD | 申请充值/红包转移/发完成消息/回调赠金 |

膨胀金转（链路 A，区别于上表红包转赠）：`E2G_TRANSFER_RECHARGE`（全部膨胀金转时尚卡）、`SHK2G/JKK2G/JZK2G/BOOK2G_TRANSFER_RECHARGE`（时尚/健康/家装/图书卡膨胀金转，支持操作=冻结/预占/下单/解冻/取消预占/通知）。
[core:代码分析 RechargeActivityTypeEnum.java 172-246 138-195]

> **E2G 特殊构造**：`E2G_TRANSFER_RECHARGE`（默认"全部膨胀金转"）`positionCode=-1`、`supportedOperateTypes=null`（源码注释"转全部类型需要单独处理"），走独立分支，勿按"E2G 套通用提交步骤"理解。
[core:代码分析 RechargeActivityTypeEnum.java 137-139]

> **非本域转赠、勿混**（含 transfer/give 字样但属其他路径的枚举，PRD 划界易混）：`MARKET_PRO_TRANSFER_RECHARGE`(marketProTransferRecharge, position16, "超市卡 pro 转充超市卡")、`FASHION_TRANSFER_RECHARGE`(fashionTransferRecharge, position5/act5, "时尚卡转时尚卡")、`SHOPPING_CARD_REFUND_GIVE`(shoppingCardRefundGive, position31, "购物卡退款转充 E 卡")、`CASHBOX_MARKET_RECHARGE`(cashboxMarketRecharge, position17, "小金库充超市卡"，cardType=1081，归充值域；2026-11 新增，不在任何转赠集合中，按 position/bizType 反查方法带 EXPANSION 过滤保证其不会被误识别为膨胀金转；对外 JSF 枚举 ExportRechargeActivityTypeEnum 同步新增)。
[core:代码分析 RechargeActivityTypeEnum.java 49,302,316]
[core:代码分析 2026-11 RechargeActivityTypeEnum.java 310-316, 553-577 快照d64d594a；ExportRechargeActivityTypeEnum.java 43]

##### 4.1 关键集合

| 集合 | 成员 | 用途 |
|------|------|------|
| `BALANCE_TRANSFER_TYPE_SET` | 上表全部 6 个（外卖卡+品牌饭卡的转赠/履约/退回） | 标识"余额转赠"类活动全集 |
| `RECHARGE_FULFILL_ACTIVITY_SET` | 4 个 `_FULFILL` + `_RETURN`（外卖卡+品牌饭卡） | **管线路由依据**：命中即走履约服务 `CommonCompleteRechargeServiceImpl`，否则走提交服务 `CommonSubmitRechargeServiceImpl` |
| `EXPANSION_TRANSFER_TYPE_LIST` | SHK2G/JKK2G/JZK2G/BOOK2G | 链路 A 入参校验白名单 |

[core:代码分析 RechargeActivityTypeEnum.java BALANCE_TRANSFER_TYPE_SET/427 RECHARGE_FULFILL_ACTIVITY_SET/422 EXPANSION_TRANSFER_TYPE_LIST/416-420]
[core:代码分析 RechargePipLineUtils.java getRechargeServiceByActivityType/56-63]

##### 4.2 收礼类型映射（ReceivedGiftTypeEnum）

履约服务据此区分领取/退回方向：

| 枚举 | code | 含义 | 对应活动类型 |
|------|------|------|------|
| `RECEIVE` | 10 | 收礼领取 | `MEAL_CARD_..._FULFILL`、`MEAL_BRAND_CARD_..._FULFILL` |
| `RETURN` | 20 | 收礼过期返还 | `MEAL_CARD_..._RETURN`、`MEAL_BRAND_CARD_..._RETURN` |

[core:代码分析 ReceivedGiftTypeEnum.java 11-55]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#4. 转赠活动类型枚举（RechargeActivityTypeEnum）` |

---
schema_version: 1
id: TRANSFERGIFT-RULE-010
type: business-rule
title: transfer-gift · 9. MQ 消息流（转赠状态变更消…
domain: transfer-gift
tags:
- '9.'
- MQ
- 消息流
- 转赠状态变更消息
- transfer-gift
- transfer-gift:9. MQ 消息流（转赠状态变更消息）
summary: 9. MQ 消息流（转赠状态变更消息） 9.1 消费侧（送礼系统/礼品卡 → 卡中台） Topic 配置 Key Handler 触发场景 异常重投 ------ --------- --------- ------ GiveGift.Receive.topic
  MqGiveGiftReceiveMsgHandler…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#9. MQ 消息流（转赠状态变更消息）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:9. MQ 消息流（转赠状态变更消息）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 359
  legacy_end_line: 430
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 9. MQ 消息流（转赠状态变更消息）
  conclusion: 9. MQ 消息流（转赠状态变更消息） 9.1 消费侧（送礼系统/礼品卡 → 卡中台） Topic 配置 Key Handler 触发场景 异常重投 ------ --------- --------- ------
    GiveGift.Receive.topic MqGiveGiftReceiveMsgHandler…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 9. MQ 消息流（转赠状态变更消…

## 定义
9. MQ 消息流（转赠状态变更消息） 9.1 消费侧（送礼系统/礼品卡 → 卡中台） Topic 配置 Key Handler 触发场景 异常重投 ------ --------- --------- ------ GiveGift.Receive.topic MqGiveGiftReceiveMsgHandler…

## 结构
#### 9. MQ 消息流（转赠状态变更消息）

##### 9.1 消费侧（送礼系统/礼品卡 → 卡中台）

| Topic 配置 Key | Handler | 触发场景 | 异常重投 |
|------|---------|---------|------|
| `GiveGift.Receive.topic` | `MqGiveGiftReceiveMsgHandler` | 收礼领取→触发履约（Fulfill） | 异常 throw 重投 |
| `GiveGift.Return.topic` | `MqGiveGiftReturnMsgHandler` | 超时未领取→触发退回（Return） | 异常 throw 重投 |
| `GiftCardRecharge.CallBack.topic` | `MqGiftCardRechargeCallBackMsgHandler` | 礼品卡本金到账回调→续跑履约阶段二 | 静默消费不重投 |
| `RechargeSubmit.rollback.topic` | `MqRollBackRechargeMsgHandler` | 充值下单回滚 | — |
| `giftcard.recharge.topic` | `MqRechargeMsgHandler` | 银行对账成功→链路 A 支付闭环→按需解冻膨胀金 | 异常 throw 重投 |

[core:代码分析 MqGiveGiftReceiveMsgHandler.java consumeMessage/49-99]
[core:代码分析 MqGiveGiftReturnMsgHandler.java consumeMessage/47-97]
[core:代码分析 MqGiftCardRechargeCallBackMsgHandler.java consumeMessage/42-81]
[core:代码分析 MqRechargeMsgHandler.java consumeMessage/processSuccessCardRecharge]
[core:配置 spring-config-mq.xml giftcard.recharge.topic/85-87]
[core:研发文档 05-MQ消息能力.md 消息流全景图/418-421]

###### 链路 A 支付闭环消费者（MqRechargeMsgHandler）

链路 A（膨胀金转）支付完成的实际驱动者：消费银行对账成功消息（`PS_DuiZhang_Success` 解析出 OrderSuccessVo，`confirmStatus==3` 才处理）→ 查单幂等（状态已是 `payComplete`/`unfreezeSuccess` 直接跳过，防 MQ 重复消费）→ **条件解冻**：活动类型为 `E2G_TRANSFER_RECHARGE` 或 ∈ `EXPANSION_TRANSFER_TYPE_LIST`（膨胀金转）→ 调 `operateSingleTransExpansion` 解冻膨胀金 → 置 `unfreezeSuccess`/`unfreezeFail`；否则仅置 `payComplete`。
> 注：§6 提交管线 step8 `doUnfreeze` 列出了解冻步骤，但链路 A 线上解冻实际由本对账消费者独立触发，是独立链路环节。
[core:代码分析 MqRechargeMsgHandler.java consumeMessage/processSuccessCardRecharge]

###### RollBack 消费门禁（MqRollBackRechargeMsgHandler）

`RechargeSubmit.rollback.topic` 消费前置状态门禁：订单不存在→抛异常重试；**订单进行中（既不在 `ORDER_SUCCESS_STATUS` 也不在 `ORDER_FAIL_STATUS`）→ 抛异常待重试**（不硬回滚进行中单，体现"回滚需等提交单落定"的时序保护）；否则置 `waitRollbackAll` 走回滚。
[core:代码分析 MqRollBackRechargeMsgHandler.java consumeMessage/52-58]

##### 9.2 生产侧（卡中台 → 下游）

| Topic 配置 Key | Producer | 目标系统 | 触发场景 | 异常 |
|------|---------|------|---------|------|
| `recharge.receive.topic` | `ReceiveGiftEventMqProducer` | 礼品卡系统 | 收礼履约-申请本金充值 | throw |
| `recharge.expired.topic` | `GiveGiftExpiredMqProducer` | 礼品卡系统 | 过期退回-申请本金充值 | throw |
| `recharge.complete.topic` | `RechargeCompleteMqProducer` | 下游业务方 | 履约/退回全部完成通知 | throw |

[core:代码分析 ReceiveGiftEventMqProducer.java sendMessage/27-43]
[core:代码分析 GiveGiftExpiredMqProducer.java sendMessage/28-44]
[core:代码分析 RechargeCompleteMqProducer.java sendMessage/29-45]
[core:研发文档 05-MQ消息能力.md 生产侧/431-433]

##### 9.3 收礼消息消费门禁（MqGiveGiftReceiveMsgHandler）

消息须同时满足才消费（`checkMsgParam`）：
- giveGiftType ∈ `SUPPORT_GIVE_TYPE_LIST`={40}（存量 E 卡）
- receiveRechargeStatus ∈ {10}（充值中）
- receiveStatus ∈ {40}（领取）
- action ∈ `ACTION_LIST`={2,3}（群转赠/单转赠）
- dataVersion == 2（走卡中台的版本）
- detailEventPOS 非空

退回消息门禁（`MqGiveGiftReturnMsgHandler.checkMsgParam`）：giveGiftType∈{40} ∧ action∈{2,3} ∧ dataVersion==2 ∧ detailEventPOS 非空（不校验 receiveStatus）。
[core:代码分析 MqGiveGiftReceiveMsgHandler.java checkMsgParam/197-212]
[core:代码分析 MqGiveGiftReturnMsgHandler.java checkMsgParam/111-124]
[core:代码分析 RechargePipLineUtils.java SUPPORT_GIVE_TYPE_LIST/25 RECEIVE_RECHARGE_STATUS_LIST/26 RECEIEVE_STATUS_LIST/27 ACTION_LIST/28 DATA_VERSION/32]

##### 9.4 业务场景定位（GiftMqBizEnum）

`getByBizTypeAndAction(bizType, action, sceneType)` 定位唯一场景：bizType（空或1=京东饭卡，2=品牌饭卡）+ action(2,3) + sceneType(RECEIVE/RETURN)。每个场景绑定"提交活动类型 rechargeSubmitActivityType"与"履约活动类型 rechargeCompleteActivityTypeEnum"。例：京东饭卡+单/群转赠+RECEIVE → 提交=`MEAL_CARD_TRANSFER_PRESENT_RECHARGE`、履约=`MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL`。
[core:代码分析 GiftMqBizEnum.java 全枚举/15-54 getByBizTypeAndAction/94-106]
[core:代码分析 Constants.java GIFT_MQ_SCENE_TYPE_RETURN/174 GIFT_MQ_SCENE_TYPE_RECEIVE/179]

##### 9.5 收礼/退回订单的幂等（订单存在性）

收礼/退回 Handler 先按 `pin + 履约活动类型 + outApplyId` 查履约单（`queryReceiveOrder`/`queryReturnOrder`）：已存在则复用其 paramJson 续跑；不存在则由原送礼单 paramJson 构建并 `initRechargeCompleteModel` 落库新履约单。配合状态机门禁实现"重复消息不重复履约"。
[core:代码分析 MqGiveGiftReceiveMsgHandler.java queryReceiveOrder/101-111 consumeMessage/71-86]
[core:代码分析 MqGiveGiftReturnMsgHandler.java queryReturnOrder/99-109]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#9. MQ 消息流（转赠状态变更消息）` |

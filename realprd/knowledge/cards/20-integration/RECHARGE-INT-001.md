---
schema_version: 1
id: RECHARGE-INT-001
type: integration
title: recharge · 13. RPC 依赖
domain: recharge
tags:
- '13.'
- RPC
- 依赖
- recharge
- recharge:13. RPC 依赖
summary: 13. RPC 依赖 外部系统/接口 用途 关键行为 -------------- ------ --------- 礼品卡购卡服务 IGiftCardPurchaseServiceRpc（SOA： com.jd.giftcard.soa.purchase.client.service.PurchaseService…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#13. RPC 依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: recharge:13. RPC 依赖
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 312
  legacy_end_line: 343
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# recharge · 13. RPC 依赖

## 定义
13. RPC 依赖 外部系统/接口 用途 关键行为 -------------- ------ --------- 礼品卡购卡服务 IGiftCardPurchaseServiceRpc（SOA： com.jd.giftcard.soa.purchase.client.service.PurchaseService…

## 结构
#### 13. RPC 依赖

| 外部系统/接口 | 用途 | 关键行为 |
|--------------|------|---------|
| 礼品卡购卡服务 IGiftCardPurchaseServiceRpc（SOA：`com.jd.giftcard.soa.purchase.client.service.PurchaseService`） | 提单 marketSubmitOrder / 获取支付链接 getPayUrl / 失败回滚 rollbackBalance | 重试上限1次；提单超时反查；channel=28、systemName=virtual-card-sdk `[core:代码分析 GiftCardPurchaseServiceRpcImpl.java 40-84/381-399]` |
| 激励中台 ISupermarketCardRechargeWriteServiceRpc（SOA：`com.jd.jgame.orders.gift.sdk.activity.SupermarketCardRechargeWriteService`） | 预占活动库存 deductRechargeActStock | 成功码=0；重试上限1次；信用充 targetMemberId≠certificateId 时附带 cardInfo(virtualMemberId) `[core:代码分析 ISupermarketCardRechargeWriteServiceRpcImpl.java 47-90]` |
| 膨胀金 IMyExpansionMoneyServiceRpc（实为**钱包域** SOA：`com.jdd.shopping.wallet.front.export.transEcard.TransEcardResource`） | 冻结/解冻 operateSingleTransExpansion、查询 querySingleTransExpansionInfo | 转充场景冻结原卡并二次查实时本金/赠金 `[core:代码分析 CommonSubmitRechargeServiceImpl.java doFreezeAndReQuery/doUnfreeze 321-465][core:代码分析 MyExpansionMoneyServiceRpcImpl.java 19]` |
| 红包核销 IHongBaoConsumeServiceRpc（SOA：`com.jd.hongbao.trade.client.service.HongBaoConsumeService`） | 核销 consumeHongBao、冲正 correctHongBao | 转赠场景按子属性明细构建红包列表 `[core:代码分析 CommonSubmitRechargeServiceImpl.java doCheckAndConsumeHongBao/doCorrectHongBao 209-258]` |
| 红包发放 IHongBaoSendServiceRpc（SOA：`com.jd.hongbaocube.client.service.HongBaoSendService`） | 履约转移 transferHongBao | 履约链路赠金到账 `[core:代码分析 CommonCompleteRechargeServiceImpl.java doHongBaoTransfer 130-146]` |
| 礼品卡 IMyGiftCardServiceRpc | queryMemberAndVendorMapping | 品牌饭卡 mid 路由查询开卡映射 `[core:代码分析 SubmitGiftCardRechargeStrategy.java doRouteMidForRecharge 218-237]` |
| MQ 生产者 | 取消预占/预占更新/履约完成/收礼/退回 | reserveCancel、preAllocateUpdate、rechargeComplete、receiveGiftEvent、giveGiftExpired `[core:代码分析 CommonSubmitRechargeServiceImpl.java 90-94][core:代码分析 CommonCompleteRechargeServiceImpl.java 52-59]` |

##### 13.1 MQ 拓扑（topic + 消费者）
`[core:代码分析 spring-config-mq.xml]`

生产者（充值域）：

| Producer | topic 配置名 | 触发场景 |
|---|---|---|
| preAllocateUpdateMqProducer | allocate.update.topic | 下单成功后通知激励更新（SEND_UPDATE_MSG） |
| reserveCancelMqProducer | allocate.cancel.topic | 失败补偿取消预占（CANCEL_PRE_ALLOCATE） |
| rechargeCompleteMqProducer | recharge.complete.topic | 履约完成（SEND_COMPLETE_MSG, rechargeStatus=30） |
| receiveGiftEventMqProducer | recharge.receive.topic | 收礼领取履约（RECEIVE 本金充值申请） |
| giveGiftExpiredMqProducer | recharge.expired.topic | 收礼过期退回（RETURN 本金充值申请） |

消费者（充值相关）：
- giftcard.recharge.topic → MqRechargeMsgHandler（礼品卡充值消息）
- `GiftCardRecharge.CallBack.topic` → MqGiftCardRechargeCallBackMsgHandler（**充值回调，驱动履约**）
- RechargeSubmit.rollback.topic → MqRollBackRechargeMsgHandler（充值回滚）
- GiveGift.Receive.topic / GiveGift.Return.topic → 收礼领取/退回 Handler
- expansion.refund.topic → MqExpansionRefundMsgHandler（膨胀金退款）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#13. RPC 依赖` |

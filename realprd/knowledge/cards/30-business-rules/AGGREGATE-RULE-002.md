---
schema_version: 1
id: AGGREGATE-RULE-002
type: business-rule
title: call-chains · 3. MQ 消息流全景
domain: aggregate
tags:
- '3.'
- MQ
- 消息流全景
- aggregate
- call-chains:3. MQ 消息流全景
summary: 3. MQ 消息流全景 消费方向（外部 → 卡中台） topic 配置名 生产方 触发场景 域 ------------ -------- --------- --- GiveGift.Receive.topic 送礼系统 收礼领取
  → 触发转赠履约（Fulfill） transfer-gift GiveGift.R…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/call-chains.md#3. MQ 消息流全景
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: call-chains:3. MQ 消息流全景
  legacy_type: section
  legacy_path: core/_aggregate/call-chains.md
  legacy_line: 85
  legacy_end_line: 116
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. MQ 消息流全景
  conclusion: 3. MQ 消息流全景 消费方向（外部 → 卡中台） topic 配置名 生产方 触发场景 域 ------------ -------- --------- --- GiveGift.Receive.topic 送礼系统
    收礼领取 → 触发转赠履约（Fulfill） transfer-gift GiveGift.R…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# call-chains · 3. MQ 消息流全景

## 定义
3. MQ 消息流全景 消费方向（外部 → 卡中台） topic 配置名 生产方 触发场景 域 ------------ -------- --------- --- GiveGift.Receive.topic 送礼系统 收礼领取 → 触发转赠履约（Fulfill） transfer-gift GiveGift.R…

## 结构
#### 3. MQ 消息流全景

##### 消费方向（外部 → 卡中台）

| topic 配置名 | 生产方 | 触发场景 | 域 |
|------------|--------|---------|---|
| `GiveGift.Receive.topic` | 送礼系统 | 收礼领取 → 触发转赠履约（Fulfill） | transfer-gift |
| `GiveGift.Return.topic` | 送礼系统 | 超时未领 → 触发退回（Return） | transfer-gift |
| `GiftCardRecharge.CallBack.topic` | 礼品卡系统 | 本金到账回调 → 续跑履约阶段二（驱动履约，静默消费不重投）| recharge/transfer-gift |
| `RechargeSubmit.rollback.topic` | 礼品卡系统 | 充值下单回滚 | recharge |
| `giftcard.recharge.topic` | 礼品卡系统/银行对账 | 对账成功 → 链路A(膨胀金转)支付闭环：条件解冻膨胀金（MqRechargeMsgHandler，confirmStatus==3 才处理）| recharge/transfer-gift |
| `expansion.refund.topic` | 膨胀金系统 | 膨胀金退款 | global |
| `kaapply.result.topic` | KA 系统 | KA 审核结果 → 推进认款到终态 | claim-fund |
| `send.deal.result.topic` | 备查系统 | 备查处理结果 → 按订单更新（含乱序补偿）。**同 topic 挂两个消费者**（MqSendDealHandler 走 jmq.transport、MqSendDealResultHandler 走 card 库 jmq.refund.transport），逻辑相同都调 sendDealConsume，潜在重复消费 | claim-fund |
| `cmp.jmq.ccp.user.relation.topic` | CCP 平台 | CCP 用户关系变更 | global |

##### 生产方向（卡中台 → 外部）

| topic 配置名 | 目标系统 | 触发场景 | 域 |
|------------|---------|---------|---|
| `recharge.receive.topic` | 礼品卡系统 | 收礼履约—申请本金充值 | transfer-gift |
| `recharge.expired.topic` | 礼品卡系统 | 过期退回—申请本金充值 | transfer-gift |
| `recharge.complete.topic` | 下游业务方 | 履约/退回全部完成通知 | recharge/transfer-gift |
| `allocate.cancel.topic` | 激励中台 | 取消预占（异常补偿） | recharge |
| `allocate.update.topic` | 激励中台 | 下单成功通知 | recharge |
| `remittance.topic` | 备查系统 | 审批通过后创建认款申请单 | claim-fund |
| `giftcardpromotion.rollback.topic` | 礼品卡促销 | 活动资格回滚 | recharge |

> ★ **转赠两阶段履约 MQ 链路**（最复杂）：`GiveGift.Receive/Return`（入）触发阶段一 → 卡中台发 `recharge.receive/expired`（出）给礼品卡 → 礼品卡本金到账后发 `GiftCardRecharge.CallBack`（入）续跑阶段二 → 完成后发 `recharge.complete`（出）通知业务方。任一环节失败由定时任务重试兜底。 [core:transfer-gift.md §7.1, §9]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/call-chains.md#3. MQ 消息流全景` |

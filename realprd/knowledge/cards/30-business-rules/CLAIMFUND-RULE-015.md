---
schema_version: 1
id: CLAIMFUND-RULE-015
type: business-rule
title: claim-fund · 15. 关键 MQ
domain: claim-fund
tags:
- '15.'
- 关键
- MQ
- claim-fund
- claim-fund:15. 关键 MQ
summary: 15. 关键 MQ MQ 方向 触发点 处理 ---- ------ -------- ------ remittanceEventMqProducer 发送 XBP 审批通过后 通知备查系统创建认款申请单（先发消息后更新，保一致性）
  KaApplyResultMsg 消费 KA 系统审核结果 kaApplyResu…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#15. 关键 MQ
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:15. 关键 MQ
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 483
  legacy_end_line: 509
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 15. 关键 MQ
  conclusion: 15. 关键 MQ MQ 方向 触发点 处理 ---- ------ -------- ------ remittanceEventMqProducer 发送 XBP 审批通过后 通知备查系统创建认款申请单（先发消息后更新，保一致性）
    KaApplyResultMsg 消费 KA 系统审核结果 kaApplyResu…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 15. 关键 MQ

## 定义
15. 关键 MQ MQ 方向 触发点 处理 ---- ------ -------- ------ remittanceEventMqProducer 发送 XBP 审批通过后 通知备查系统创建认款申请单（先发消息后更新，保一致性） KaApplyResultMsg 消费 KA 系统审核结果 kaApplyResu…

## 结构
#### 15. 关键 MQ

| MQ | 方向 | 触发点 | 处理 |
|----|------|--------|------|
| remittanceEventMqProducer | 发送 | XBP 审批通过后 | 通知备查系统创建认款申请单（先发消息后更新，保一致性） |
| KaApplyResultMsg | 消费 | KA 系统审核结果 | kaApplyResultConsume → 推进至 CLAIM_SUCESS |
| SendDealResultMsg | 消费 | 备查系统处理结果 | sendDealConsume → modifyByOrderId；乱序则反向补偿/重试 |

[core:代码分析 ClaimXbpApiCallBackService.java 160-165 / ClaimFundBizServiceImpl.java 209-359]

##### 15.1 Topic 配置项 [core:代码分析 jmq.properties 70-82 / spring-config-mq.xml / spring-config-card-mq.xml]

| 配置项 | topic 值 | 方向 | Handler | transport |
|--------|---------|------|---------|-----------|
| `kaapply.result.topic` | `kaApplyResult` | 消费 | `MqKaApplyResultHandler` | jmq4Transport |
| `send.deal.result.topic` | `sendDealResult` | 消费 | `MqSendDealHandler` | jmq.transport |
| `send.deal.result.topic` | `sendDealResult` | 消费 | `MqSendDealResultHandler` | jmq.refund.transport(card库) |
| `remittance.topic` | `remittance` | 生产 | `RemittanceEventMqProducer` | jmq4 |

> ⚠️ **`sendDealResult` 同一 topic 挂两个消费者**（`MqSendDealHandler` 走 jmq.transport、`MqSendDealResultHandler` 走 card 库 jmq.refund.transport），二者 handler 逻辑相同都调 `sendDealConsume`，**潜在重复消费**。[core:代码分析 spring-config-mq.xml 96-98 / spring-config-card-mq.xml 14-18]

##### 15.2 remittance MQ 报文字段构成 [core:代码分析 MqConverterUtils·buildRemittanceConvert 65-99]

XBP 审批 PASS 后发出 `RemittanceMsg`：dataSource=15、remittanceAmount=totalAmount、applyNo=`claimFundId-pin`、orders(orderNo/pin/orderAmount)、createPin/pin、remittanceCompany、remittanceTime、claId=collectId、balanceProcessing=3、applyYn=1、remittancePurposes=1、remittanceRule=1、checkRule=2。业务键(topic key)=claimFundId。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#15. 关键 MQ` |

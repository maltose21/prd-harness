---
schema_version: 1
id: GLOBAL-RULE-007
type: business-rule
title: global · 关键 MQ Topic
domain: global
tags:
- 关键
- MQ
- Topic
- global
- global:关键 MQ Topic
summary: 关键 MQ Topic 完整清单见 09-配置与开关.md 。[来源:研发文档 09-配置与开关.md] 消费 ：giftcard.recharge.topic（充值对账成功）、expansion.refund.topic（膨胀金退款）、kaapply.result.topic（KA审核结果）、send.deal.r…
confidence: tentative
source_refs:
- knowledge/core/global.md#关键 MQ Topic
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:关键 MQ Topic
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 301
  legacy_end_line: 310
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 关键 MQ Topic
  conclusion: 关键 MQ Topic 完整清单见 09-配置与开关.md 。[来源:研发文档 09-配置与开关.md] 消费 ：giftcard.recharge.topic（充值对账成功）、expansion.refund.topic（膨胀金退款）、kaapply.result.topic（KA审核结果）、send.deal.r…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 关键 MQ Topic

## 定义
关键 MQ Topic 完整清单见 09-配置与开关.md 。[来源:研发文档 09-配置与开关.md] 消费 ：giftcard.recharge.topic（充值对账成功）、expansion.refund.topic（膨胀金退款）、kaapply.result.topic（KA审核结果）、send.deal.r…

## 结构
#### 关键 MQ Topic

> 完整清单见 `09-配置与开关.md`。[来源:研发文档 09-配置与开关.md]

**消费**：giftcard.recharge.topic（充值对账成功）、expansion.refund.topic（膨胀金退款）、kaapply.result.topic（KA审核结果）、send.deal.result.topic（备查处理结果）、GiveGift.Receive/Return.topic（赠送收礼/过期退回）、GiftCardRecharge.CallBack.topic（本金到账回调）、RechargeSubmit.rollback.topic（充值下单回滚）、cmp.jmq.ccp.user.relation.topic（CCP用户关系变更）

**生产**：allocate.cancel.topic（取消预占→激励中台）、allocate.update.topic（下单成功→激励中台）、recharge.complete.topic（充值完成通知）、recharge.expired.topic（礼赠过期退回→礼品卡）、recharge.receive.topic（收礼事件→礼品卡）、remittance.topic（创建认领单→备查）、giftcardpromotion.rollback.topic（活动资格回滚→礼品卡）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#关键 MQ Topic` |

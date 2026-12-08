---
schema_version: 1
id: TRANSFERGIFT-RULE-008
type: business-rule
title: transfer-gift · 7. 履约/退回管线：Common…
domain: transfer-gift
tags:
- '7.'
- 履约
- 退回管线：CommonCompleteRechargeServiceImpl
- 链路
- B
- 第二段
- transfer-gift
- transfer-gift:7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）
summary: 7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段） RECHARGE FULFILL ACTIVITY SET 命中（即所有 FULFILL / RETURN 活动类型）时由本服务处理。
  doSubmitRecharge 顺序 5 步： [core:代码分析…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 294
  legacy_end_line: 325
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）
  conclusion: 7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段） RECHARGE FULFILL ACTIVITY SET 命中（即所有 FULFILL / RETURN
    活动类型）时由本服务处理。 doSubmitRecharge 顺序 5 步： [core:代码分析…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 7. 履约/退回管线：Common…

## 定义
7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段） RECHARGE FULFILL ACTIVITY SET 命中（即所有 FULFILL / RETURN 活动类型）时由本服务处理。 doSubmitRecharge 顺序 5 步： [core:代码分析…

## 结构
#### 7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）

`RECHARGE_FULFILL_ACTIVITY_SET` 命中（即所有 `_FULFILL`/`_RETURN` 活动类型）时由本服务处理。`doSubmitRecharge` 顺序 5 步：
[core:代码分析 CommonCompleteRechargeServiceImpl.java doSubmitRecharge/68-95]

| 步 | 方法 | 操作类型 | 关键行为 |
|----|------|------|------|
| 1 | **doGiftCardCharge** | applyChargeGiftCard | 按方向发 MQ 给礼品卡：`RECEIVE` 类→`sendGiftReceiveMq`(收礼)；`RETURN` 类→`sendGiftReturnMq`(退回)。成功→`giftCardChargeApplySuccess` |
| 2 | **doHongBaoTransfer** | transferHongBao | 赠金>0 时调红包 `transferHongBao` 把赠金红包转给收礼人；成功→`hongbaoTransferSuccess`，失败→`hongbaoTransferFail` |
| 3 | doSendAwardBack | sendAwardBack | 当前方法体为空（仅占位/门禁），回调礼品卡赠金信息预留 |
| 4 | **doSendCompleteMq** | sendCompleteMsg | 发充值完成 MQ（`recharge.complete.topic`），含 receivedGiftType、rechargeStatus=30(完成)；成功→`rechargeOrderComplete`(终态) |
| 5 | doBizLog | — | 业务日志 |

##### 7.1 两阶段履约（关键状态流转）

履约/退回**不是一次跑完**，分两阶段，中间靠礼品卡本金到账回调串联：

1. **阶段一**（收礼/退回 MQ 触发）：`doGiftCardCharge` 发收礼/退回 MQ 给礼品卡 → 状态 `giftCardChargeApplySuccess`（nextOptSet 为空）→ 本次调用结束（红包转移步骤被门禁拦下，因 ApplySuccess 不允许 transferHongBao）。
2. **阶段二**（礼品卡本金到账回调 `GiftCardRecharge.CallBack` 触发）：`MqGiftCardRechargeCallBackMsgHandler` 校验 rechargeStatus=10(成功)，置状态 `giftCardChargeComplete`（nextOptSet={transferHongBao,sendCompleteMsg}）并写回订单号，再调 `doSubmitRecharge` 续跑 → 执行红包转移 + 发完成消息 → `rechargeOrderComplete`。
[core:代码分析 CommonCompleteRechargeServiceImpl.java doGiftCardCharge/148-164 doHongBaoTransfer/130-146 doSendCompleteMq/103-123]
[core:代码分析 MqGiftCardRechargeCallBackMsgHandler.java consumeMessage/42-81]
[core:代码分析 RechargeOrderStatusEnum.java giftCardChargeApplySuccess/86-87 giftCardChargeComplete/93-95]

##### 7.2 履约 vs 退回的方向区分

`doGiftCardCharge` 用 `ReceivedGiftTypeEnum` 判向：
- `RECEIVE.rechargeActivityTypeEnumSet` 含当前类型 → `sendGiftReceiveMq`（`ReceiveGiftEventMqProducer` → `recharge.receive.topic`）
- `RETURN.rechargeActivityTypeEnumSet` 含当前类型 → `sendGiftReturnMq`（`GiveGiftExpiredMqProducer` → `recharge.expired.topic`）
[core:代码分析 CommonCompleteRechargeServiceImpl.java doGiftCardCharge/152-158 sendGiftReceiveMq/171-175 sendGiftReturnMq/197-201]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）` |

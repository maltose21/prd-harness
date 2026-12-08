---
schema_version: 1
id: RECHARGE-RULE-006
type: business-rule
title: recharge · 6. 履约主流程（CommonComplet…
domain: recharge
tags:
- '6.'
- 履约主流程
- CommonCompleteRechargeServiceImpl.doSubmitRecharge
- recharge
- recharge:6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）
summary: 6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge） 用于转赠类活动的"履约/退回"阶段。 [core:代码分析 CommonCompleteRechargeServiceImpl.java
  doSubmitRecharge 68-95] - 1 充…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 147
  legacy_end_line: 156
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）
  conclusion: 6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge） 用于转赠类活动的"履约/退回"阶段。 [core:代码分析 CommonCompleteRechargeServiceImpl.java
    doSubmitRecharge 68-95] - 1 充…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 6. 履约主流程（CommonComplet…

## 定义
6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge） 用于转赠类活动的"履约/退回"阶段。 [core:代码分析 CommonCompleteRechargeServiceImpl.java doSubmitRecharge 68-95] - 1 充…

## 结构
#### 6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）

用于转赠类活动的"履约/退回"阶段。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doSubmitRecharge 68-95]`

- **1 充值本金**（doGiftCardCharge）：收礼类(RECEIVE)发收礼 MQ，退回类(RETURN)发退回 MQ；成功→GIFT_CARD_CHARGE_APPLY_SUCCESS；异常→抛 BizException。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doGiftCardCharge 148-164]`
- **2 充值赠金**（doHongBaoTransfer）：bonusAmount>0 时调红包转移 `transferHongBao`；非成功码→HONG_BAO_TRANSFER_FAIL，成功→HONG_BAO_TRANSFER_SUCCESS。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doHongBaoTransfer 130-146]`
- **3 通知礼品卡赠金到账**（doSendAwardBack）：当前为空实现，仅保留操作门控。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doSendAwardBack 97-101]`
- **4 发送充值成功消息**（doSendCompleteMq）：发完成 MQ，置 RECHARGE_ORDER_COMPLETE（充值订单履约完成，终态）。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doSendCompleteMq 103-123]`
- 关键常量：RECHARGE_STATUS_COMPLETE=30、RECEIVE_RECHARGE_STATUS_WAIT_RECHARGE=10、RECEIVE_STATUS_RECIEVE=40。`[core:代码分析 CommonCompleteRechargeServiceImpl.java 44-47]`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）` |

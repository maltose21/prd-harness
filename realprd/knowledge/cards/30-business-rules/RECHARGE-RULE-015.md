---
schema_version: 1
id: RECHARGE-RULE-015
type: business-rule
title: recharge · 16. 数据模型
domain: recharge
tags:
- '16.'
- 数据模型
- recharge
- recharge:16. 数据模型
summary: 16. 数据模型 核心模型 SubmitRechargeOrderModel（领域模型，与 DB 模型 CardRechargeOrderDO 基本一致）。 [core:代码分析 CardRechargeOrderService.java
  convertSubmitRechargeModel2CardRecharge…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#16. 数据模型
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:16. 数据模型
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 381
  legacy_end_line: 398
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 16. 数据模型
  conclusion: 16. 数据模型 核心模型 SubmitRechargeOrderModel（领域模型，与 DB 模型 CardRechargeOrderDO 基本一致）。 [core:代码分析 CardRechargeOrderService.java
    convertSubmitRechargeModel2CardRecharge…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 16. 数据模型

## 定义
16. 数据模型 核心模型 SubmitRechargeOrderModel（领域模型，与 DB 模型 CardRechargeOrderDO 基本一致）。 [core:代码分析 CardRechargeOrderService.java convertSubmitRechargeModel2CardRecharge…

## 结构
#### 16. 数据模型

核心模型 SubmitRechargeOrderModel（领域模型，与 DB 模型 CardRechargeOrderDO 基本一致）。`[core:代码分析 CardRechargeOrderService.java convertSubmitRechargeModel2CardRechargeOrderDO 132-162]`

关键字段及 DB 映射：
- pin / uuid / paramJson（原始请求JSON）
- rechargeActivityId（活动id，DB: rechargeActId）、rechargePriceId、rechargeActivityTypeEnum（DB: rechargeType）
- targetMemberId（DB: memberId）、sourceCardId / sourceCardInfo（来源卡）
- rechargeAmount（本金，DB: principalAmount）、bonusAmount（赠金）、bonusType、creditServiceFee
- preAllocateId（DB: resourceLockId 预占流水）、preAllocateResult（DB: resourceLockResult）
- orderId（京东订单号）、orderResult、rechargeOrderStatusEnum（DB: rechargeState）
- outApplyId（外部申请id：履约类=newReceiveGiftId，其余=newGiveGiftId）、receivePin
- activityBindingMemberId（品牌饭卡活动绑定卡）、actEnvProfiles（激励环境标）、ext（含 retryTimes / payUrl / RETRY_FINAL_MSG）

存储：`card_recharge_order` 按 pin 哈希取模分表，分表数由 `table.nums` 配置（`TableUtil.getTableIndexFull(pin, tableNum)`）。`[core:代码分析 CardRechargeOrderService.java 34-35/61/160]`

实际建表列（DDL）`[core:代码分析 CardRechargeOrdertMapper.xml]`：id, pin, uuid, param(全量入参JSON, LONGVARCHAR), recharge_act_id, recharge_price_id, recharge_type(=活动枚举code), recharge_sub_type, recharge_state(=状态枚举code), card_id, member_id(目标mid), source_card_id, source_card_info, principal_amount(本金), bonus_amount(赠金), bonus_type, currency, resource_lock_id(=预占deductId), resource_lock_result, order_id(=jdOrderId), order_result, create_time, update_time, ext(retryTimes/payUrl等JSON), out_apply_id(送礼/收礼外部单号), receive_pin。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#16. 数据模型` |

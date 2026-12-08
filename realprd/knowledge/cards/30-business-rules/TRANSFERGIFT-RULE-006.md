---
schema_version: 1
id: TRANSFERGIFT-RULE-006
type: business-rule
title: transfer-gift · 5. 操作类型与状态机（转赠的状态…
domain: transfer-gift
tags:
- '5.'
- 操作类型与状态机
- 转赠的状态流转核心
- transfer-gift
- transfer-gift:5. 操作类型与状态机（转赠的状态流转核心）
summary: 5. 操作类型与状态机（转赠的状态流转核心） 5.1 操作类型枚举（RechargeOperateTypeEnm） 操作 code 含义 所属阶段 ------ ------ ------ freeze / unfreeze
  冻结 / 解冻（原卡/膨胀金） 充值单前 preAllocate / cancelPreAl…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#5. 操作类型与状态机（转赠的状态流转核心）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:5. 操作类型与状态机（转赠的状态流转核心）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 189
  legacy_end_line: 257
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. 操作类型与状态机（转赠的状态流转核心）
  conclusion: 5. 操作类型与状态机（转赠的状态流转核心） 5.1 操作类型枚举（RechargeOperateTypeEnm） 操作 code 含义 所属阶段 ------ ------ ------ freeze / unfreeze
    冻结 / 解冻（原卡/膨胀金） 充值单前 preAllocate / cancelPreAl…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 5. 操作类型与状态机（转赠的状态…

## 定义
5. 操作类型与状态机（转赠的状态流转核心） 5.1 操作类型枚举（RechargeOperateTypeEnm） 操作 code 含义 所属阶段 ------ ------ ------ freeze / unfreeze 冻结 / 解冻（原卡/膨胀金） 充值单前 preAllocate / cancelPreAl…

## 结构
#### 5. 操作类型与状态机（转赠的状态流转核心）

##### 5.1 操作类型枚举（RechargeOperateTypeEnm）

| 操作 code | 含义 | 所属阶段 |
|------|------|------|
| freeze / unfreeze | 冻结 / 解冻（原卡/膨胀金） | 充值单前 |
| preAllocate / cancelPreAllocate | 预占 / 取消预占（激励库存） | 充值单前 |
| **checkAndConsumeHongBao** | 校验并核销红包 | 充值单前（转赠提交） |
| **correctHongBao** | 冲正红包（失败补偿） | 充值单前（转赠提交） |
| order | 下单（礼品卡提单） | 下单 |
| **rollbackGiftCard** | 本金回滚（提单超时） | 下单后补偿 |
| sendUpdateMsg | 通知激励下单成功 | 下单后 |
| getUrl | 获取充值链接 | 下单后 |
| **applyChargeGiftCard** | 申请充值下单（发收礼/退回 MQ 给礼品卡） | 履约 |
| **transferHongBao** | 红包转移（赠金转给收礼人） | 履约 |
| **sendAwardBack** | 回调礼品卡赠金发放信息 | 履约 |
| **sendCompleteMsg** | 发送履约完成 MQ | 履约 |

[core:代码分析 RechargeOperateTypeEnm.java 7-30]

##### 5.2 状态机（RechargeOrderStatusEnum）—— 状态全枚举 + nextOptSet 门禁

每个状态携带 `nextOptSet`（允许的后继操作）与 `needRetry`（是否需定时任务重试）。管线每步执行前 `RechargePipLineUtils.checkOptAvailable` 双重判断：**该活动类型支持该操作 ∧ 当前状态的 nextOptSet 含该操作**，二者皆满足才执行（这是断点续传/防重的核心机制）。
[core:代码分析 RechargePipLineUtils.java checkOptAvailable/40-49]

订单前/下单阶段状态：

| 状态 code | 含义 | nextOptSet（允许后继） | needRetry |
|------|------|------|:---:|
| init | 初始化待执行 | freeze/preAllocate/checkAndConsumeHongBao/order | — |
| freezeSuccess | 原卡冻结成功 | preAllocate/order/unfreeze | — |
| freezeFail | 原卡冻结失败 | unfreeze | — |
| preAllocateSuccess | 预占成功 | order/unfreeze | — |
| preAllocateFail | 预占失败 | unfreeze/cancelPreAllocate | — |
| **consumeHongBaoSuccess** | 核销红包成功 | order | — |
| **consumeHongBaoFail** | 核销红包失败 | correctHongBao | — |
| submitOrderSuccess | 下单成功 | getUrl/sendUpdateMsg | — |
| submitOrderFail | 下单失败 | order/unfreeze/cancelPreAllocate/correctHongBao | — |
| preAllocateCancel | 预占取消 | unfreeze | — |
| correctHongBaoSuccess | 回收回滚成功 | （终态，空） | — |
| correctHongBaoFail | 回收回滚失败 | correctHongBao | 是 |
| unfreezeSuccess | 原卡解冻成功 | （终态，空） | — |
| unfreezeFail | 原卡解冻失败 | unfreeze | 是 |
| **rollbackGiftCardSuccess** | 回滚本金成功 | correctHongBao | 是 |
| **rollbackGiftCardFail** | 回滚本金失败 | rollbackGiftCard | 是 |
| waitRollbackAll | 等待回滚全部 | rollbackGiftCard/correctHongBao | 是 |
| payComplete | 支付完成 | （终态，空） | — |

下单后（履约）阶段状态：

| 状态 code | 含义 | nextOptSet（允许后继） | needRetry |
|------|------|------|:---:|
| giftCardChargeInit | 充值履约初始化开始 | applyChargeGiftCard/transferHongBao | 是 |
| giftCardChargeApplySuccess | 本金充值申请成功 | （空，等礼品卡本金到账回调） | — |
| giftCardChargeApplyFail | 本金充值申请失败 | applyChargeGiftCard | 是 |
| **giftCardChargeComplete** | 本金充值完成（回调后置入） | transferHongBao/sendCompleteMsg | 是 |
| **hongbaoTransferSuccess** | 赠金转移成功 | sendCompleteMsg/sendAwardBack | 是 |
| **hongbaoTransferFail** | 赠金转移失败 | transferHongBao | 是 |
| retryFinalDone | 重试到上限（终态） | （空） | — |
| **rechargeOrderComplete** | 充值订单履约完成（终态） | （空） | — |

终态：`correctHongBaoSuccess`、`unfreezeSuccess`、`payComplete`、`retryFinalDone`、`rechargeOrderComplete`。
`ORDER_SUCCESS_STATUS`={submitOrderSuccess,payComplete,unfreezeSuccess}；`ORDER_FAIL_STATUS`={freezeFail,preAllocateFail,preAllocateCancel,consumeHongBaoFail,submitOrderFail,correctHongBaoSuccess,unfreezeSuccess,retryFinalDone}。
`getRechargeStatusListNeedRetry()` 汇总所有 needRetry=true 状态，供 `AsyncRechargeDaemonJob` 扫描重试。
[core:代码分析 RechargeOrderStatusEnum.java 全枚举/15-108 ORDER_SUCCESS_STATUS/117-119 ORDER_FAIL_STATUS/124-127 getRechargeStatusListNeedRetry/174-182]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#5. 操作类型与状态机（转赠的状态流转核心）` |

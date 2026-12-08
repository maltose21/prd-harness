---
schema_version: 1
id: RECHARGE-RULE-012
type: business-rule
title: recharge · 12. 幂等机制
domain: recharge
tags:
- '12.'
- 幂等机制
- recharge
- recharge:12. 幂等机制
summary: 12. 幂等机制 多层幂等保障： 1. 入口防重表 ： transferRechargeIdempotentService.checkTransaction(pin+uuid+bizScene) 落 request idempotent
  表（按 pin 2 表分片 getTableIndexFull(pin, 2)…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#12. 幂等机制
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:12. 幂等机制
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 303
  legacy_end_line: 311
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 12. 幂等机制
  conclusion: 12. 幂等机制 多层幂等保障： 1. 入口防重表 ： transferRechargeIdempotentService.checkTransaction(pin+uuid+bizScene) 落 request
    idempotent 表（按 pin 2 表分片 getTableIndexFull(pin, 2)…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 12. 幂等机制

## 定义
12. 幂等机制 多层幂等保障： 1. 入口防重表 ： transferRechargeIdempotentService.checkTransaction(pin+uuid+bizScene) 落 request idempotent 表（按 pin 2 表分片 getTableIndexFull(pin, 2)…

## 结构
#### 12. 幂等机制

多层幂等保障：
1. **入口防重表**：`transferRechargeIdempotentService.checkTransaction(pin+uuid+bizScene)` 落 `request_idempotent` 表（按 pin **2 表分片** `getTableIndexFull(pin, 2)`，TABLE_SLICE_SIZE=2）；三态 PROCESS(处理中，重复请求抛 IllegalStateException "Duplicate request")/COMPLETED(已完成，查库取历史订单直接构建返回，不重复执行)/失败态(更新为 PROCESS 重试)；执行完成后 `completeTransaction` 置 COMPLETED。`[core:代码分析 SubmitGiftCardRechargeStrategy.java doBusiness/checkTransaction/completeTransaction 156-167/335-347][core:代码分析 TransferRechargeIdempotentService.java 89-104]`
2. **分布式锁**：`doSubmitRecharge-uuid-{uuid}` 锁 5 秒，抢锁失败直接返回。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge 122/131-137]`
3. **提单反查幂等**：礼品卡 `marketSubmitOrder` 返回 null（超时）时自动 `queryMarketOrder` 反查订单结果；提单成功码集合 `ORDER_SUCCESS_LIST={0,1001,1002}`。`[core:代码分析 GiftCardPurchaseServiceRpcImpl.java marketSubmitOrder 52-69]`
4. **第三方幂等键**：传给礼品卡的 `thirdOrderId = preAllocateId（存在时）否则 uuid`。`[core:代码分析 CommonSubmitRechargeServiceImpl.java buildMarketSubmitOrderReqDto 723]`
5. **操作级幂等**：checkOptAvailable 基于状态机 nextOptSet 防止重复推进已完成步骤（见第7节）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#12. 幂等机制` |

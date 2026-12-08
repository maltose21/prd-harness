---
schema_version: 1
id: RECHARGE-RULE-008
type: business-rule
title: recharge · 8. 充值订单状态机（RechargeOrd…
domain: recharge
tags:
- '8.'
- 充值订单状态机
- RechargeOrderStatusEnum
- domain
- 层为真相
- recharge
- recharge:8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）
summary: 8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相） 完整状态枚举（code / 描述 / 允许的下一步操作 / 是否需重试） [core:代码分析 RechargeOrderStatusEnum.java（domain）15-108]
  ： 状态 code 描述 下一步操作集…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 165
  legacy_end_line: 204
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）
  conclusion: 8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相） 完整状态枚举（code / 描述 / 允许的下一步操作 / 是否需重试） [core:代码分析 RechargeOrderStatusEnum.java（domain）15-108]
    ： 状态 code 描述 下一步操作集…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 8. 充值订单状态机（RechargeOrd…

## 定义
8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相） 完整状态枚举（code / 描述 / 允许的下一步操作 / 是否需重试） [core:代码分析 RechargeOrderStatusEnum.java（domain）15-108] ： 状态 code 描述 下一步操作集…

## 结构
#### 8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）

完整状态枚举（code / 描述 / 允许的下一步操作 / 是否需重试）`[core:代码分析 RechargeOrderStatusEnum.java（domain）15-108]`：

| 状态 code | 描述 | 下一步操作集 | needRetry |
|-----------|------|-------------|-----------|
| init | 初始化待执行 | 冻结/预占/校验核销红包/下单 | 否 |
| freezeSuccess | 原卡冻结成功 | 预占/下单/解冻 | 否 |
| freezeFail | 原卡冻结失败 | 解冻 | 否 |
| preAllocateSuccess | 预占成功 | 下单/解冻 | 否 |
| preAllocateFail | 预占失败 | 解冻/取消预占 | 否 |
| consumeHongBaoSuccess | 核销红包成功 | 下单 | 否 |
| consumeHongBaoFail | 核销红包失败 | 冲正红包 | 否 |
| submitOrderSuccess | 下单成功 | 获取链接/通知激励 | 否 |
| submitOrderFail | 下单失败 | 下单/解冻/取消预占/冲正红包 | 否 |
| preAllocateCancel | 预占取消 | 解冻 | 否 |
| correctHongBaoSuccess | 回收回滚成功 | 无 | 否 |
| correctHongBaoFail | 回收回滚失败 | 冲正红包 | 是 |
| unfreezeSuccess | 原卡解冻成功 | 无 | 否 |
| unfreezeFail | 原卡解冻失败 | 解冻 | 是 |
| rollbackGiftCardSuccess | 回滚本金成功 | 冲正红包 | 是 |
| rollbackGiftCardFail | 回滚本金失败 | 本金回滚 | 是 |
| waitRollbackAll | 等待回滚全部 | 本金回滚/冲正红包 | 是 |
| payComplete | 支付完成 | 无 | 否 |
| giftCardChargeInit | 充值履约初始化开始 | 申请充值下单/红包转移 | 是 |
| giftCardChargeApplySuccess | 本金充值申请成功 | 无 | 否 |
| giftCardChargeApplyFail | 本金充值申请失败 | 申请充值下单 | 是 |
| giftCardChargeComplete | 本金充值完成 | 红包转移/发送完成MQ | 是 |
| hongbaoTransferSuccess | 赠金转移成功 | 发送完成MQ/赠金回调 | 是 |
| hongbaoTransferFail | 赠金转移失败 | 红包转移 | 是 |
| retryFinalDone | 重试到上限（终态） | 无 | 否 |
| rechargeOrderComplete | 充值订单履约完成（终态） | 无 | 否 |

聚合状态集合 `[core:代码分析 RechargeOrderStatusEnum.java 117-127]`：
- `ORDER_SUCCESS_STATUS` = {下单成功, 支付完成, 原卡解冻成功}
- `ORDER_FAIL_STATUS` = {冻结失败, 预占失败, 预占取消, 核销红包失败, 下单失败, 回收回滚成功, 原卡解冻成功, 重试到上限}
- 需重试状态集合 `getRechargeStatusListNeedRetry()` = 所有 needRetry=true 的状态（异步守护任务据此扫描）。`[core:代码分析 RechargeOrderStatusEnum.java getRechargeStatusListNeedRetry 174-182]`

> 注：export 层另有 `ExportRechargeOrderStatusEnum`（仅 12 个状态：init/freezeSuccess/freezeFail/preAllocateSuccess/preAllocateFail/submitOrderSuccess/submitOrderFail/preAllocateCancel/orderCardTransferSuccess/orderCardTransferFail/unfreezeSuccess/unfreezeFail），为对外裁剪版，与 domain 层不完全一致；流程真相以 domain 层为准。`[core:代码分析 ExportRechargeOrderStatusEnum.java 8-21]`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）` |

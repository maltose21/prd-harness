---
schema_version: 1
id: TRANSFERGIFT-RULE-001
type: business-rule
title: transfer-gift · 0. 域定位与两条独立转赠链路（首…
domain: transfer-gift
tags:
- '0.'
- 域定位与两条独立转赠链路
- 首要区分
- transfer-gift
- transfer-gift:0. 域定位与两条独立转赠链路（首要区分）
summary: 0. 域定位与两条独立转赠链路（首要区分） 转赠域承载"用户把卡/余额转给他人"，代码中存在 两条互相独立、不可混写 的链路，二者用不同活动类型、不同入口、不同状态机： 链路 触发入口 活动类型族 载体 履约方式 ------
  --------- ----------- ------ --------- A. 膨胀金…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#0. 域定位与两条独立转赠链路（首要区分）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:0. 域定位与两条独立转赠链路（首要区分）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 8
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 0. 域定位与两条独立转赠链路（首要区分）
  conclusion: 0. 域定位与两条独立转赠链路（首要区分） 转赠域承载"用户把卡/余额转给他人"，代码中存在 两条互相独立、不可混写 的链路，二者用不同活动类型、不同入口、不同状态机： 链路 触发入口 活动类型族 载体 履约方式 ------
    --------- ----------- ------ --------- A. 膨胀金…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 0. 域定位与两条独立转赠链路（首…

## 定义
0. 域定位与两条独立转赠链路（首要区分） 转赠域承载"用户把卡/余额转给他人"，代码中存在 两条互相独立、不可混写 的链路，二者用不同活动类型、不同入口、不同状态机： 链路 触发入口 活动类型族 载体 履约方式 ------ --------- ----------- ------ --------- A. 膨胀金…

## 结构
#### 0. 域定位与两条独立转赠链路（首要区分）

转赠域承载"用户把卡/余额转给他人"，代码中存在**两条互相独立、不可混写**的链路，二者用不同活动类型、不同入口、不同状态机：

| 链路 | 触发入口 | 活动类型族 | 载体 | 履约方式 |
|------|---------|-----------|------|---------|
| **A. 膨胀金升级转礼品卡** | JSF 接口 `applyTransferRecharge`（主动调用） | `EXPANSION_TRANSFER_TYPE_LIST`（时尚/健康/家装/图书卡膨胀金转），默认 `E2G_TRANSFER_RECHARGE` | 膨胀金资产→礼品卡 | 同步申请 + 异步提单（线程池） |
| **B. 外卖卡/品牌饭卡转赠** | MQ 消息驱动（送礼系统收礼/退回消息） | `MEAL_CARD_TRANSFER_PRESENT_RECHARGE` / `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE` 及其 `_FULFILL` / `_RETURN` | **红包（HongBao）作为赠金转赠载体** | 含履约(Fulfill)+退回(Return)两方向，两阶段（先申请本金充值→礼品卡本金到账回调→再转红包+发完成消息） |

⚠️ **关键事实**：`ApplyTransferRechargeStrategy` 是链路 A（膨胀金升级），其 `checkParam` 强制校验 `activityType ∈ EXPANSION_TRANSFER_TYPE_LIST`，`handleParam` 缺省填 `E2G_TRANSFER_RECHARGE`，**不处理外卖卡转赠**。链路 B 的外卖卡转赠由送礼系统的 MQ 消息进入卡中台，走 `CommonSubmitRechargeServiceImpl`（提交）与 `CommonCompleteRechargeServiceImpl`（履约/退回）。Product 层若把两者混为一谈以 Core 为准。
[core:代码分析 ApplyTransferRechargeStrategy.java checkParam/156-172 handleParam/222-237]
[core:代码分析 RechargeActivityTypeEnum.java EXPANSION_TRANSFER_TYPE_LIST/416-420]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#0. 域定位与两条独立转赠链路（首要区分）` |

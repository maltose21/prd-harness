---
schema_version: 1
id: AGGREGATE-RULE-006
type: business-rule
title: config-and-rules · 3. 活动类型矩阵（卡类型…
domain: aggregate
tags:
- '3.'
- 活动类型矩阵
- 卡类型
- ×
- 充值方式
- →
- 支持操作集
- aggregate
summary: 3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集） 活动类型（RechargeActivityTypeEnum）决定提交/履约管线裁剪哪些步骤。操作集是流程门控的静态来源。 全量 41 项 （覆盖各卡种×充值形态：普通充/送礼/转赠/信用充/膨胀金转/退款赠卡/月卡）；子资产类型
  SubPropertyTyp…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/config-and-rules.md#3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: config-and-rules:3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集）
  legacy_type: section
  legacy_path: core/_aggregate/config-and-rules.md
  legacy_line: 136
  legacy_end_line: 149
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集）
  conclusion: 3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集） 活动类型（RechargeActivityTypeEnum）决定提交/履约管线裁剪哪些步骤。操作集是流程门控的静态来源。 全量 41 项 （覆盖各卡种×充值形态：普通充/送礼/转赠/信用充/膨胀金转/退款赠卡/月卡）；子资产类型
    SubPropertyTyp…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# config-and-rules · 3. 活动类型矩阵（卡类型…

## 定义
3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集） 活动类型（RechargeActivityTypeEnum）决定提交/履约管线裁剪哪些步骤。操作集是流程门控的静态来源。 全量 41 项 （覆盖各卡种×充值形态：普通充/送礼/转赠/信用充/膨胀金转/退款赠卡/月卡）；子资产类型 SubPropertyTyp…

## 结构
#### 3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集）

> 活动类型（RechargeActivityTypeEnum）决定提交/履约管线裁剪哪些步骤。操作集是流程门控的静态来源。**全量 41 项**（覆盖各卡种×充值形态：普通充/送礼/转赠/信用充/膨胀金转/退款赠卡/月卡）；子资产类型 SubPropertyTypeEnum **21 项七元组**（subTypeId/name/hongbaoOrg/hongbaoOrgFlag/bizType/cardType/isGiftCard）；充值订单状态 RechargeOrderStatusEnum **26 项**（各带 nextOptSet）。三张枚举明细归各域 core，此处只留计数与门控要点。

| 玩法 | 操作集类型 | 操作枚举 | 溯源 |
|------|-----------|---------|------|
| 普通充/送礼/信用充/周期充 | 预占型 5 操作 | preAllocate, cancelPreAllocate, order, getUrl, sendUpdateMsg | [core:meal-card.md §2] |
| 外卖品牌卡信用充（111） | 预占型 5 操作 | 同上 | [core:meal-card.md §123] |
| 周期充值（autoMealCard） | 两个独立活动类型 | 普通103 / 赠送104 | [core:meal-card.md §2.6] |

> 完整活动类型枚举（41 项全量表）→ [core:recharge.md §10] [core:meal-card.md §2]；跨域枚举计数索引 → [core:global.md §全局枚举补充]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/config-and-rules.md#3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集）` |

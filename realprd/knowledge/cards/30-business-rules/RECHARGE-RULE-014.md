---
schema_version: 1
id: RECHARGE-RULE-014
type: business-rule
title: recharge · 15. 品牌饭卡 mid 路由（doRout…
domain: recharge
tags:
- '15.'
- 品牌饭卡
- mid
- 路由
- doRouteMidForRecharge
- recharge
- recharge:15. 品牌饭卡 mid 路由（doRouteMidForRecharge）
summary: 15. 品牌饭卡 mid 路由（doRouteMidForRecharge） 仅当活动配置 cardType = 外卖品牌卡（MEAL BRAND CARD）时执行，用于把聚合id/普通mid 路由到实际充值子卡。 [core:代码分析
  SubmitGiftCardRechargeStrategy.java doRo…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#15. 品牌饭卡 mid 路由（doRouteMidForRecharge）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:15. 品牌饭卡 mid 路由（doRouteMidForRecharge）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 373
  legacy_end_line: 380
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 15. 品牌饭卡 mid 路由（doRouteMidForRecharge）
  conclusion: 15. 品牌饭卡 mid 路由（doRouteMidForRecharge） 仅当活动配置 cardType = 外卖品牌卡（MEAL BRAND CARD）时执行，用于把聚合id/普通mid 路由到实际充值子卡。
    [core:代码分析 SubmitGiftCardRechargeStrategy.java doRo…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 15. 品牌饭卡 mid 路由（doRout…

## 定义
15. 品牌饭卡 mid 路由（doRouteMidForRecharge） 仅当活动配置 cardType = 外卖品牌卡（MEAL BRAND CARD）时执行，用于把聚合id/普通mid 路由到实际充值子卡。 [core:代码分析 SubmitGiftCardRechargeStrategy.java doRo…

## 结构
#### 15. 品牌饭卡 mid 路由（doRouteMidForRecharge）

仅当活动配置 cardType = 外卖品牌卡（MEAL_BRAND_CARD）时执行，用于把聚合id/普通mid 路由到实际充值子卡。`[core:代码分析 SubmitGiftCardRechargeStrategy.java doRouteMidForRecharge 199-249]`
- 入参携带 relatedGroupCardInfos 时直接取；否则调 queryMemberAndVendorMapping 查开卡映射
- 路由出两个 mid：targetMemberId（实际充值子卡）+ activityBindingMemberId（活动绑定的普通卡）
- 二者任一为空 → 抛 RuntimeException("路由目标memberId失败")
- 信用充模式下，激励预占传 activityBindingMemberId 作为 certificateId

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#15. 品牌饭卡 mid 路由（doRouteMidForRecharge）` |

---
schema_version: 1
id: RECOMMENDATION-RULE-016
type: business-rule
title: recommendation · 月卡计次接入推荐链路（2026-…
domain: recommendation
tags:
- 月卡计次接入推荐链路
- 2026-11
- 细节归
- meal-card
- 域
- recommendation
- recommendation:月卡计次接入推荐链路（2026-11，细节归 meal-card 域）
summary: 月卡计次接入推荐链路（2026-11，细节归 meal-card 域） 月卡代我充次数分配改 背包式 + 充值并使用次数改 净差额口径 。本域只记推荐链路可见行为，完整机制（灰度双锁/门店×波次×地址归堆）见 knowledge/core/meal-card.md。
  - 分配：usageByMid 按赠金抵扣降序逐…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#月卡计次接入推荐链路（2026-11，细节归 meal-card 域）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:月卡计次接入推荐链路（2026-11，细节归 meal-card 域）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 412
  legacy_end_line: 419
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 月卡计次接入推荐链路（2026-11，细节归 meal-card 域）
  conclusion: 月卡计次接入推荐链路（2026-11，细节归 meal-card 域） 月卡代我充次数分配改 背包式 + 充值并使用次数改 净差额口径 。本域只记推荐链路可见行为，完整机制（灰度双锁/门店×波次×地址归堆）见 knowledge/core/meal-card.md。
    - 分配：usageByMid 按赠金抵扣降序逐…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 月卡计次接入推荐链路（2026-…

## 定义
月卡计次接入推荐链路（2026-11，细节归 meal-card 域） 月卡代我充次数分配改 背包式 + 充值并使用次数改 净差额口径 。本域只记推荐链路可见行为，完整机制（灰度双锁/门店×波次×地址归堆）见 knowledge/core/meal-card.md。 - 分配：usageByMid 按赠金抵扣降序逐…

## 结构
#### 月卡计次接入推荐链路（2026-11，细节归 meal-card 域）

> 月卡代我充次数分配改**背包式** + 充值并使用次数改**净差额口径**。本域只记推荐链路可见行为，完整机制（灰度双锁/门店×波次×地址归堆）见 knowledge/core/meal-card.md。

- 分配：usageByMid 按赠金抵扣降序逐 mid 装入，动态门槛 need>余额余量+充值余量则该 mid 跳过（后续更小 mid 仍可能装下），整卡互斥（need≤余额余量进余额集否则进充值集），消耗顺序严格先扣余额再扣充值；余额足够判定 availableBalance≥totalCount
- 充值并使用次数 = **净差额 max(0, 选中卡总消耗 unit − 账户可用余额)**，不取候选态总数（背包淘汰后偏大）；unUsed/unUsedRecommend 按 fillUnUsedMonthlyCardInfo 同一消耗顺序统一回填
- 入参地基（漏检补充）：商品维度新增店铺一级类目(storeCategoryLevel1Id)/配送地址/店铺地址(四级行政区+经纬度)转换透传（GiftCardQueryServiceImpl:293-325, OrderProductInfoDTO:58-70），是『门店×波次×地址』计次的输入侧链路 [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:2944-3090; RechargeHelper.java:1999-2090; MonthlyCardUsageCalculator.java:29-80]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#月卡计次接入推荐链路（2026-11，细节归 meal-card 域）` |

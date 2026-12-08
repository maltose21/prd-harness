---
schema_version: 1
id: SHOPDISPLAY-RULE-005
type: business-rule
title: shop-display · 5. 余额聚合逻辑（queryBal…
domain: shop-display
tags:
- '5.'
- 余额聚合逻辑
- queryBalanceById
- shop-display
- shop-display:5. 余额聚合逻辑（queryBalanceById）
summary: 5. 余额聚合逻辑（queryBalanceById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceById/539-594] 按以下顺序聚合，任一关键查询失败即整体降级（SYSTEM
  DEGRADATION）： 1. 查询项须含 BAL…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#5. 余额聚合逻辑（queryBalanceById）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:5. 余额聚合逻辑（queryBalanceById）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 156
  legacy_end_line: 170
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. 余额聚合逻辑（queryBalanceById）
  conclusion: 5. 余额聚合逻辑（queryBalanceById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceById/539-594] 按以下顺序聚合，任一关键查询失败即整体降级（SYSTEM
    DEGRADATION）： 1. 查询项须含 BAL…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 5. 余额聚合逻辑（queryBal…

## 定义
5. 余额聚合逻辑（queryBalanceById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceById/539-594] 按以下顺序聚合，任一关键查询失败即整体降级（SYSTEM DEGRADATION）： 1. 查询项须含 BAL…

## 结构
#### 5. 余额聚合逻辑（queryBalanceById）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceById/539-594]
按以下顺序聚合，任一关键查询失败即整体降级（SYSTEM_DEGRADATION）：
1. 查询项须含 BALANCE 或 JUST_BALANCE，否则跳过返回空成功
2. 查本金：`myGiftCardServiceRpc.queryCardDetailById` 取本金卡详情；失败→降级
3. 查金额组成（转赠次数）：仅当卡类型 `checkNeedQueryBalanceComponent` 且无子卡（或子卡命中），且开关 `isQueryTradeBalanceComponent` 开 + 查询项含 BALANCE_COMPONENT 时，调 `tradeAccountServiceRpc.getBalanceComponent`，资产代码固定 `STORED_VALUE_FOOD_CARD` [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceComponent/219-228, getTradeAccountQueryParamDto/236-242]
4. 查赠金：`queryHongBaoDetailById` 取红包余额（getUsableBalance）；失败→降级
5. 聚合本+赠金：`mergeGiftInfoToPrincipal` 把赠金按红包体系(orgFlag)+memberId 绑定到本金/子卡，累加 giveAmountTotal、acceptBonusBalance [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java mergeGiftInfoToPrincipal/621-640, addAmountToPrincipal/645-662]
6. 仅本金、赠金两路均 SUCCESS 时整体置 SUCCESS

聚合卡（mid 前缀为 BIZ_TYPE_FOR_GROUP）：赠金 memberId 列表需通过 `getHongBaoRelatedMemberIdList` 展开；外卖品牌饭卡需先 `queryMemberAndVendorMapping` 查开卡信息取子项 mid，当前红包明细只支持查单个体系（多体系未来改造）。 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java getHongBaoRelatedMemberIdList/954-994]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#5. 余额聚合逻辑（queryBalanceById）` |

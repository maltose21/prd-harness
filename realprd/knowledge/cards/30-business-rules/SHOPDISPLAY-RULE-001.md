---
schema_version: 1
id: SHOPDISPLAY-RULE-001
type: business-rule
title: shop-display · 1. 域定位与边界
domain: shop-display
tags:
- '1.'
- 域定位与边界
- shop-display
- shop-display:1. 域定位与边界
summary: 1. 域定位与边界 商详展示域负责在商品详情页及相关页面展示卡相关信息，包括四类查询能力： 1. 按卡 ID 查详情 （商详核心）——查单张卡的余额、明细、扩展信息 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java
  doBusiness/136-167] 2. 资产汇…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#1. 域定位与边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:1. 域定位与边界
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 11
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 域定位与边界
  conclusion: 1. 域定位与边界 商详展示域负责在商品详情页及相关页面展示卡相关信息，包括四类查询能力： 1. 按卡 ID 查详情 （商详核心）——查单张卡的余额、明细、扩展信息 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java
    doBusiness/136-167] 2. 资产汇…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 1. 域定位与边界

## 定义
1. 域定位与边界 商详展示域负责在商品详情页及相关页面展示卡相关信息，包括四类查询能力： 1. 按卡 ID 查详情 （商详核心）——查单张卡的余额、明细、扩展信息 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/136-167] 2. 资产汇…

## 结构
#### 1. 域定位与边界

商详展示域负责在商品详情页及相关页面展示卡相关信息，包括四类查询能力：
1. **按卡 ID 查详情**（商详核心）——查单张卡的余额、明细、扩展信息 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/136-167]
2. **资产汇总查询**——查购物卡数量+总余额聚合 [core:代码分析 QueryGiftCardBaseInfoStrategy.java doBusiness/93-117]
3. **充值档位信息入口**（商详卡权益楼层入口）——路由到各卡类型的档位查询策略 [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64]
4. **E 卡/沃尔玛卡分页查询**——可用/不可用卡分页列表 [core:代码分析 QueryVirtualCardService.java doBusiness/56-94]

排序/置顶能力位于**分页列表查询**（QueryGiftCardForPageStrategy），非按卡 ID 详情查询。 [core:代码分析 QueryGiftCardForPageStrategy.java topGiftCard/387-418]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#1. 域定位与边界` |

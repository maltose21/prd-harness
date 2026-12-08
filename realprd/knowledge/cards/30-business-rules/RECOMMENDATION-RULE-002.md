---
schema_version: 1
id: RECOMMENDATION-RULE-002
type: business-rule
title: recommendation · E卡与购物卡推档位核心差异
domain: recommendation
tags:
- E卡与购物卡推档位核心差异
- recommendation
- recommendation:E卡与购物卡推档位核心差异
summary: E卡与购物卡推档位核心差异 关键架构点 ：E卡和购物卡共用同一组策略类，主链路分流实际靠 查档位并发3路 （E卡促销由独立第3路 queryGiftCardPromotionInfoStrategy 并发查询）+ cardType
  枚举 （E卡 cardType="3"， hasECard 判定触发 needVali…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#E卡与购物卡推档位核心差异
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:E卡与购物卡推档位核心差异
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 21
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: E卡与购物卡推档位核心差异
  conclusion: E卡与购物卡推档位核心差异 关键架构点 ：E卡和购物卡共用同一组策略类，主链路分流实际靠 查档位并发3路 （E卡促销由独立第3路 queryGiftCardPromotionInfoStrategy 并发查询）+ cardType
    枚举 （E卡 cardType="3"， hasECard 判定触发 needVali…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · E卡与购物卡推档位核心差异

## 定义
E卡与购物卡推档位核心差异 关键架构点 ：E卡和购物卡共用同一组策略类，主链路分流实际靠 查档位并发3路 （E卡促销由独立第3路 queryGiftCardPromotionInfoStrategy 并发查询）+ cardType 枚举 （E卡 cardType="3"， hasECard 判定触发 needVali…

## 结构
#### E卡与购物卡推档位核心差异

> **关键架构点**：E卡和购物卡共用同一组策略类，主链路分流实际靠**查档位并发3路**（E卡促销由独立第3路 `queryGiftCardPromotionInfoStrategy` 并发查询）+ **cardType 枚举**（E卡 cardType="3"，`hasECard` 判定触发 needValidNewUser）。`SubPropertyTypeEnum.isGiftCard` 字段确存在（E卡=true / 购物卡=false），但主要用于红包域分流（`getHongbaoItemDto` 因 isGiftCard=true 返回 null），并非主链路 if 分支。

| 维度 | E卡（subType=3, isGiftCard=true） | 购物卡（超市卡/时尚卡等, isGiftCard=false） |
|------|------|------|
| **活动查询** | `QueryGiftCardPromotionInfoStrategy` → `myGiftCardServiceRpc.queryGiftCardPromotionInfo` | `QueryGiftCardRechargeInfoStrategy` → 激励系统 |
| **赠品类型** | `BONUS_CARD_GROUP=3`（赠品是E卡） | `BONUS_HONG_BAO_GROUP=1`（赠品是红包） |
| **赠金验资** | `myGiftCardServiceRpc.checkPromotionToken`（礼品卡促销token校验） | `hongBaoSendServiceRpc.validateHbRule`（红包领取资格校验） |
| **红包系统** | **不走**（getHongbaoItemDto 因 isGiftCard=true 返回 null） | **走**（构建 HongbaoItemDto） |
| **新人标触发** | SimpleStrategy 中检测到 E 卡直接设 needValidNewUser=true | SimpleStrategy 中纯购物卡不触发，需命中试金石实验 |
| **提单校验匹配** | 根据 stepId（ruleId）匹配档位 | 三段式：先本金+赠金精确匹配；空后按入参 stepId 对类型 3/2/5 的算法赠金做本金闭区间+赠金上下限匹配并覆盖入参本赠金；仍为空才走原兜底。type=4 不走区间覆盖 |

[core:代码分析 CommonRechargeInfoServiceImpl.java 第1122行、ShoppingCardRechargeInfoSimpleStrategy.java 第106行；2026-12 增量 ShoppingCardRechargeInfoCheckStrategy.java:195-237、RechargeHelper.java:3018-3070，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#E卡与购物卡推档位核心差异` |

---
schema_version: 1
id: RECOMMENDATION-RULE-008
type: business-rule
title: recommendation · 商详混合推荐策略（CardMix…
domain: recommendation
tags:
- 商详混合推荐策略
- CardMixRecommendForPDPStrategy
- recommendation
- recommendation:商详混合推荐策略（CardMixRecommendForPDPStrategy）
summary: 商详混合推荐策略（CardMixRecommendForPDPStrategy） 新建于 2026-05-06，商详页"活动楼层 + 可再享楼层"混合推荐专用策略。 - 策略类 ： CardMixRecommendForPDPStrategy
  ，通过 getCardMixRecommendForPDPOn() 开关控…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#商详混合推荐策略（CardMixRecommendForPDPStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:商详混合推荐策略（CardMixRecommendForPDPStrategy）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 111
  legacy_end_line: 150
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 商详混合推荐策略（CardMixRecommendForPDPStrategy）
  conclusion: 商详混合推荐策略（CardMixRecommendForPDPStrategy） 新建于 2026-05-06，商详页"活动楼层 + 可再享楼层"混合推荐专用策略。 - 策略类 ： CardMixRecommendForPDPStrategy
    ，通过 getCardMixRecommendForPDPOn() 开关控…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 商详混合推荐策略（CardMix…

## 定义
商详混合推荐策略（CardMixRecommendForPDPStrategy） 新建于 2026-05-06，商详页"活动楼层 + 可再享楼层"混合推荐专用策略。 - 策略类 ： CardMixRecommendForPDPStrategy ，通过 getCardMixRecommendForPDPOn() 开关控…

## 结构
#### 商详混合推荐策略（CardMixRecommendForPDPStrategy）

> 新建于 2026-05-06，商详页"活动楼层 + 可再享楼层"混合推荐专用策略。

- **策略类**：`CardMixRecommendForPDPStrategy`，通过 `getCardMixRecommendForPDPOn()` 开关控制降级
- **接口入口**：`GroupRecommendRechargeInfoService.doBusiness()` → 按 `bizSceneCode` 路由策略名
- **入参类型**：`GroupRecommendRechargeInfoParam`，核心字段 `recommendGroupInfoMap: Map<分堆key, RecommendGroupInfo>`
  - 每个分堆：`productVOList`（商品列表）+ `targetCardInfoVoList`（目标卡类型列表）
- **两个楼层 key**（`Constants` 常量）：
  - `PDP_ACTIVITY_FLOOR` — 活动楼层，**必须有可用活动才返回**
  - `PDP_KEZAIXIANG_FLOOR` — 可再享楼层，**有可用卡即返回，不依赖活动**
- **子配置机制**：主 `RecommendRechargeBizSceneConfig` 通过 `subMixRecommendBizSceneCodeSet` 持有多个子 bizSceneCode，每个子 bizScene 对应一个楼层的独立配置
- **商品按 skuUuid 去重（2026-11 新增）**：`getRecommendRechargeInfoParam` 转换参数时对商品列表去重——优先 skuUuid（多群组下比 skuId 更细），空回退 skuId，两者皆空不参与去重保留原样，保留首次出现。同 sku 多群组重复入参不再导致查卡/档位重复计算。选卡 PK 规则（品类→力度→临期→余额→品牌→cardId）与阈值（3元/120元/纯赠金优先）未变 [core:代码分析 2026-11 CardMixRecommendForPDPStrategy.java:1077-1110]

[core:代码分析 CardMixRecommendForPDPStrategy.java 2026-05-06]

##### 可再享楼层（PDP_KEZAIXIANG_FLOOR）选卡规则（代码固化）

过滤候选卡：目标卡类型 + sku 可用（取并集：方法 `buildAvailableCardMidsWithIntersection` 名含"交集"实为并集，addAll 任一SKU可用即纳入）+ 余额 > `balanceFloorLimitMapForCardType` 配置下限

从候选卡中决策1张：

1. **购物卡优先**；无购物卡时兜底推余额最大的 E 卡（相同余额取 cardId 最小）
2. **存在余额 > 待支付金额的购物卡时**（coverCards）：品类PK（图书1087>家装1086>健康1085>超市1081）→ 力度PK（赠金/本金比，scale=8 HALF_UP，纯赠金=99999999）→ 最早临期赠金PK → 余额PK → 品牌卡优先 → cardId 最小
3. **购物卡余额均 ≤ 待支付金额时**：品类PK → (待支付 < 120元：先卡控卡总余额>3元，再取纯赠金卡（本金≤0 且 赠金>0）优先，多张取赠金最大；≥120元：直接余额PK) → 品牌卡优先 → cardId 最小
4. 最终**仅返回1张**

[core:代码分析 CardMixRecommendForPDPStrategy.java#chooseKzxTargetCard, #chooseWhenCoverCardsExist, #chooseWhenAllCardsNotCover]

##### 活动楼层（PDP_ACTIVITY_FLOOR）选卡规则（代码固化）

三重过滤（满足全部才保留）：
1. 卡类型在该楼层 `targetCardInfoVoList` 指定范围内
2. 卡在当前 sku 可用集合内（`skuUuid2SuitCardMidMap`）
3. 卡上关联的 `RECHARGE_ACTIVITY_ID` 在本次查询到的活动列表内

满足条件的卡**可返回多张**，最终需有活动才输出结果。

[core:代码分析 CardMixRecommendForPDPStrategy.java#getTargetCardForActivityFloor]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#商详混合推荐策略（CardMixRecommendForPDPStrategy）` |

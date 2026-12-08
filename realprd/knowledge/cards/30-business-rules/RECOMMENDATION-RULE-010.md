---
schema_version: 1
id: RECOMMENDATION-RULE-010
type: business-rule
title: recommendation · 新增配置项（RecommendR…
domain: recommendation
tags:
- 新增配置项
- RecommendRechargeBizSceneConfig
- recommendation
- recommendation:新增配置项（RecommendRechargeBizSceneConfig）
summary: 新增配置项（RecommendRechargeBizSceneConfig） 字段 类型 默认值 作用 ------ ------ -------- ------ sdkRechargeSelectVersion Integer
  null 本仓字段及源码注释契约：按场景经 JSON 透传给 giftcard.expo…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#新增配置项（RecommendRechargeBizSceneConfig）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:新增配置项（RecommendRechargeBizSceneConfig）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 163
  legacy_end_line: 189
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 新增配置项（RecommendRechargeBizSceneConfig）
  conclusion: 新增配置项（RecommendRechargeBizSceneConfig） 字段 类型 默认值 作用 ------ ------ -------- ------ sdkRechargeSelectVersion Integer
    null 本仓字段及源码注释契约：按场景经 JSON 透传给 giftcard.expo…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 新增配置项（RecommendR…

## 定义
新增配置项（RecommendRechargeBizSceneConfig） 字段 类型 默认值 作用 ------ ------ -------- ------ sdkRechargeSelectVersion Integer null 本仓字段及源码注释契约：按场景经 JSON 透传给 giftcard.expo…

## 结构
#### 新增配置项（RecommendRechargeBizSceneConfig）

| 字段 | 类型 | 默认值 | 作用 |
|------|------|--------|------|
| `sdkRechargeSelectVersion` | `Integer` | null | 本仓字段及源码注释契约：按场景经 JSON 透传给 giftcard.export.sdk，注释约定 26 走 V26、null/其他值走最小档，独立于 `calculateMethodVersionMapForActivityType`。**外部 SDK 是否已实现/生效待其源码核实，不能由本仓确认** [core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:57-68，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e；tentative=外部行为] |
| `guardRechargeAmountThreshold` | `BigDecimal` | null/<=0 时按 1000 元 | V26 守门：仅第二小档已进入候选集时，本金 >= 阈值则回退候选集最小本金档；不是关闭守门的开关 [core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:70-78、RechargeInfoCalculateMethodHelper.java:43-49,1364-1380,1471-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e] |
| `guardGiftRatioThreshold` | `BigDecimal` | null/<=0/>1 时按 0.20，合法区间 (0,1] | V26 守门：仅第二小档已进入候选集时，赠金比例 > 阈值则回退候选集最小本金档；与本金门槛任一命中即回退且不二次守门 [core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:79-87、RechargeInfoCalculateMethodHelper.java:1364-1380,1471-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e] |
| `monthlyActivityFilterSwitch` | `Boolean` | false；null 也按关闭 | 开启时三个月卡推荐策略按活动存在 mid 裁剪 `monthlyCanUseMids`；查询+推荐策略另剔除无活动的月卡卡片。仅证明代码路径，不证明 DUCC 已开启；提单校验策略未接入 [core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:158-162、RechargeHelper.java:1315-1355,2665-2679，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e] |
| `supportAlgorithm` | `Boolean` | false；null 在 SimpleStrategy 也按关闭 | 主策略/提单校验用于实验分流；SimpleStrategy 不调用 `doDecideCalMode`，但直接以 `Boolean.TRUE.equals(supportAlgorithm)` 控制模型算法档查询标记，不能据此推定获得主策略试金石分流或运行配置已开启 [core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:163-170、ShoppingCardRechargeInfoSimpleStrategy.java:92-98,200-216，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e] |
| `subMixRecommendBizSceneCodeSet` | `Set<String>` | 空集合 | 混合推荐子 bizSceneCode 集合，`CardMixRecommendForPDPStrategy` 必须非空 |
| `balanceFloorLimitMapForCardType` | `Map<String,BigDecimal>` | null | 可再享楼层余额下限，key=卡 subTypeId，value=最低余额 |
| `skipGiftCardCheck` | `Boolean` | false | 跳过 `giftCardQueryServiceRpc.validateGiftCard` 校验，改用预填充结果（`doPreFillCardCheckResultIntoRechargeInfo`） |
| `needCardInfoForSimpleMode` | `Boolean` | false | `ShoppingCardRechargeInfoSimpleStrategy` 是否在结果中返回卡信息 |
| `ignoreFee` | `Boolean` | false | 是否忽略费项配置查询。为 true 时给查卡参数打 `IGNORE_FEE` 标记，跳过费项配置查询环节 [core:代码 RecommendRechargeBizSceneConfig.java#188-190, CommonRechargeInfoServiceImpl.java#1712-1714] |
| `midSuitPayAmountByAvailableSum` | `Boolean` | false | 混合结算下"卡维度需抵扣金额"口径：false=反向扣减（payAmount+已勾卡抵扣−该卡不可用商品抵扣，旧口径，注释标"加和逻辑稳定后删除减法逻辑"）；true=正向求和（该卡可用商品抵扣金额之和，与 payAmount/已勾卡无关；uuid 维度优先 skuId 兜底，金额=needDiscountAmount 缺失取 skuPrice+费用项求和，<0 归 0）[core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:73-79, RechargeHelper.java:1444-1553] |
| `minGiveAmountMapForCardType` | `Map<String,BigDecimal>` | null | 各卡类型最小赠金金额，V20 计算 totalGiftAmount < 该值不推 [core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:212] |
| `needQueryCrowdPool` | `Boolean` | false | 该场景是否启用人群池查询（见"档位人群池圈人"节）[core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:215] |
| `parallelRechargeRiskControl` | `Boolean` | false | 是否向活动查询 extMap 透传并行风控功能标（不覆盖 escape 最高优先级）[core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:222-226] |
| `touchstoneExperimentConfig` | `TouchstoneExperimentConfig` | null | 场景标实验过滤活动类型（layerName+paramKey，见 filterActivityTypeByExperiment 节）[core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:230] |
| `crossGroupDedupRuleMapForCardType` | `Map<String,CrossGroupDedupRuleEnum>` | null | 跨分堆择一：key=精确 subType，value=MIN/MAX/RANDOM（见"跨分堆择一"节）[core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:199-207] |
| `maxRecommendSkuSizePerGroup` / `maxRecommendSkuSize` | `Integer` | — | 订单列表卡推荐：每组 SKU 截断上限 / 总量上限（Preconditions 校验）[core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:237-244] |
| `cardRecommendConfigMap` | `Map<String,CardRecommendConfig>` | null | 订单列表卡推荐按 cardCategory 的展示配置：iconUrl 原样、useUrlTemplate 替换 {brandId}/{brandName URL编码}、textTemplate/redTextTemplate 替换 {balance}、actionText 原样；模板空/引用字段缺失/替换后残留 { 均不下发该字段 [core:代码分析 2026-11 RechargeHelper.java:103-299] |
| `rechargeRecommendConfigMap` | `Map<String,RechargeRecommendConfig>` | null | 订单列表卡推荐按 subType 的档位文案配置：textTemplate/redTextTemplate 替换 {rechargeAmount}/{totalGiftAmount}；同样缺模板/缺字段不下发 [core:代码分析 2026-11 RecommendRechargeBizSceneConfig.java:244-252] |
| `actTypeFlagConfigMap`（ShoppingCardRecommendTouchstoneConfig） | `Map<actType,ActivityRechargeFlagConfig>` | null | doDecideCalMode 新分支：按活动类型配置 defaultFlags + 分组 calModeFlags（见 doDecideCalMode 节）[core:代码分析 2026-11 ShoppingCardRecommendTouchstoneConfig.java:25-28] |

[core:代码分析 RecommendRechargeBizSceneConfig.java, CommonRechargeInfoServiceImpl.java#544]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#新增配置项（RecommendRechargeBizSceneConfig）` |

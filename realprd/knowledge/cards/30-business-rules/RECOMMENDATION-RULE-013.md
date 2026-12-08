---
schema_version: 1
id: RECOMMENDATION-RULE-013
type: business-rule
title: recommendation · 推档位策略类职责对比表
domain: recommendation
tags:
- 推档位策略类职责对比表
- recommendation
- recommendation:推档位策略类职责对比表
summary: 推档位策略类职责对比表 7 个策略类共用 recommendRechargeInfo 入口，由 DUCC RecommendRechargeBizSceneStrategyConfig 按 bizSceneCode 路由。差异集中在：是否过试金石实验、是否查新人标、是否做提单校验、入参强校验项、返回结构。
  策略类 触…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#推档位策略类职责对比表
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:推档位策略类职责对比表
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 320
  legacy_end_line: 362
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 推档位策略类职责对比表
  conclusion: 推档位策略类职责对比表 7 个策略类共用 recommendRechargeInfo 入口，由 DUCC RecommendRechargeBizSceneStrategyConfig 按 bizSceneCode
    路由。差异集中在：是否过试金石实验、是否查新人标、是否做提单校验、入参强校验项、返回结构。 策略类 触…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 推档位策略类职责对比表

## 定义
推档位策略类职责对比表 7 个策略类共用 recommendRechargeInfo 入口，由 DUCC RecommendRechargeBizSceneStrategyConfig 按 bizSceneCode 路由。差异集中在：是否过试金石实验、是否查新人标、是否做提单校验、入参强校验项、返回结构。 策略类 触…

## 结构
#### 推档位策略类职责对比表

> 7 个策略类共用 `recommendRechargeInfo` 入口，由 DUCC `RecommendRechargeBizSceneStrategyConfig` 按 `bizSceneCode` 路由。差异集中在：是否过试金石实验、是否查新人标、是否做提单校验、入参强校验项、返回结构。

| 策略类 | 触发场景 | 走试金石实验(doDecideCalMode) | 查新人标(validNewUser) | 提单校验 | 入参强校验 | 返回结构 |
|--------|---------|:---:|:---:|:---:|---------|---------|
| `ShoppingCardRechargeInfoStrategy` | 结算即买即用主策略（购物卡+E卡） | ✅ 是 | ✅ 实验命中时触发 | ❌ | products | 多档位+模拟勾选试算结果 |
| `ShoppingCardRechargeInfoSimpleStrategy` | 简化版（如购物车/列表轻量推荐） | ❌（但场景 `supportAlgorithm` 直控算法档查询） | ✅ E卡存在直接触发 | ❌ | products | 档位列表（可配 needCardInfoForSimpleMode 带卡信息） |
| `ShoppingCardRechargeInfoQueryAndRecommendStrategy` | 查询+推荐组合 | ❌ | ❌ 无新人逻辑 | ❌ | products | 档位列表 |
| `ShoppingCardRechargeInfoStrictSelectStrategy` | 严选模式（指定卡/活动精确匹配） | ❌ | ❌ 无新人逻辑 | ❌ | products | 全档位 SDK 计算结果+模拟勾选(selectVirtualCardMix) |
| `ShoppingCardRechargeInfoCheckStrategy` | **提单前校验**（下单前核对前端选定档位） | ✅ 是 | ❌ | ✅ 1:1 严格核对 | products + **rechargeStepInfoVos + selectVirtualCards** | 校验通过/失败（活动数、档位数、本赠金、stepId 逐项核对） |
| `CardRightRechargeInfoStrategy` | 商详卡权益楼层 | ❌ | ✅ E卡存在直接触发 | ❌ | products | 档位列表（跳过费项/支付方式/虚拟资产前置）。**2026-11 起主流程改带 target 版本计算**：先把场景配置 calculateMethodVersionMapForActivityType setTargetCalVersion 再 calculateRechargeInfoWithTarget——商详卡权益从『全活动统一计算』改为『活动类型×版本』粒度 [core:代码分析 2026-11 CardRightRechargeInfoStrategy.java:126-133] |
| `CardMixRecommendForPDPStrategy` | 商详活动楼层+可再享楼层混合推荐 | ❌（楼层级独立子配置） | — | ❌ | recommendGroupInfoMap | 双楼层 Map（活动楼层多张/可再享楼层1张） |
| `CardBalanceActivityRecommendStrategy`（2026-11 新增） | 订单列表卡推荐（挂 GroupRecommendRechargeInfoService 按 DUCC recommendStrategyName 路由，degradation 复用 groupRecommendRechargeInfoOn 总开关） | ❌ | ❌ | ❌ | 分堆商品组 | 每组 1 张卡+档位/文案（见下节） |

**关键差异说明**：

- **提单校验（CheckStrategy）匹配口径**：礼品卡活动（含E卡）按 `stepId(=rechargePriceId)` 匹配档位；非礼品卡改为三段式——先按本金+赠金精确匹配；为空时按入参 stepId 匹配算法赠金，仅处理 `rechargePriceType∈{3,2,5}`，本金须落闭区间且赠金须过上下限，命中后覆盖入参本赠金；仍为空才走 `getOrGenerateRechargePrice` 原兜底。`type=4` 固定金额推荐档不走该区间覆盖路径。匹配后 `checkRecommendRechargeInfo` 仍做强一致校验——活动数量、档位数量必须唯一且 1:1，本金/赠金/memberId/activityId 全等，否则返回"档位信息不匹配/数量不一致"等失败。[core:代码分析 2026-12 ShoppingCardRechargeInfoCheckStrategy.java:195-237、RechargeHelper.java:3018-3070，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **提单校验失败出参（2026-12 变更）**：七类失败分支均返回非 null 的 `RecommendRechargeInfoResult`，将相同失败原因写入 `data.subMsg`；`finish/code` 失败语义不变，不代表校验放宽或收紧。[core:代码分析 2026-12 ShoppingCardRechargeInfoCheckStrategy.java:397-469，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **SimpleStrategy 算法档查询（2026-12 变更）**：仍不调用 `doDecideCalMode`，但直接将 `Boolean.TRUE.equals(supportAlgorithm)` 写入模型 `needQueryAlgorithmRechargeInfo`；仅该模型标记为 true 时，在查询 ext 写 `queryAlgorithmRechargeInfo=true`，默认 false/null 不查询算法档。它复用查询开关，不等于自动获得主策略试金石分流。[core:代码分析 2026-12 ShoppingCardRechargeInfoSimpleStrategy.java:92-98,200-216，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **严选模式（StrictSelectStrategy）**：查卡只取第一个匹配，调 `doMatchAndFilterRechargeInfoResult` 按入参 `targetCardInfoVos` 过滤，最后 `selectVirtualCardMix` 做模拟勾选试算，输出全档位即买即用计算结果 [core:代码 ShoppingCardRechargeInfoStrictSelectStrategy.java#100-160]
- **降级开关**：所有购物卡策略 `degradation()` 统一受 `metaData.isRecommendShoppingCardRechargeInfoSwitch()` 控制，开关关闭即降级 [core:代码 #203-206]
- **信用充默认勾选（selectRechargePrice）**：仅信用饭卡（首档 supportCreditRecharge=true）且传功能标 `FUNCTION_MARK_GET_SELECT_RESULT` 时做模拟勾选试算；判"一单回本"——赠金抵扣 < creditRechargeFee 则 CAN_COVER_MARK=false，不默认勾选。默认勾选 = 卡支持默认勾选 && 可一单回本。开关 `isEnableSelectRechargePrice()` 关闭则整步跳过 [core:代码分析 selectRechargePrice]
- **月卡默认全量勾选（2026-11 新增）**：DUCC `defaultSelectMonthlyRechargePrice=true` 或（功能标 DEFAULT_SELECT_MONTHLY_STEP_WHEN_COVER_FEE 命中 且 前置已算出可一单回本 giftAmountCanCoverRechargeFee=true）时主动勾选全部月卡档位（MonthlyCardHelper.shouldDefaultSelectMonthlyStep）[core:代码分析 2026-11 MonthlyCardHelper.java:50-76; CommonRechargeInfoServiceImpl.java:2437; ExpKeyConstants.java:242-250]
- **查询推荐/严选的到手价扩展透传（2026-12 变更）**：`FinalPriceCalConfig` 新增 `extMap`；Monthly QueryAndRecommend、Monthly StrictSelect、Shopping QueryAndRecommend、Shopping StrictSelect 四处均把 `cardQueryResultVo.extMap` 放入到手价 SDK 配置。其他未改策略不能据此推定同样透传；外部 SDK 如何消费各 key 不在本仓证明范围内。[core:代码分析 2026-12 RechargeHelper.java:881-890、MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:174-188、MonthlyCardRechargeInfoStrictSelectStrategy.java:166-176、ShoppingCardRechargeInfoQueryAndRecommendStrategy.java:139-155、ShoppingCardRechargeInfoStrictSelectStrategy.java:140-156，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

##### 订单列表卡推荐策略（CardBalanceActivityRecommendStrategy，2026-11 新增）

> 流程：截断（每组 maxRecommendSkuSizePerGroup 按序截断+总量 maxRecommendSkuSize 校验）→ 合并查卡查活动 → 档位计算（calculateVersion 按 getCalculateVersionMapForCardType，过滤被风控抹赠金 RISK_MARK 活动）→ 每组选1张卡 → 组装+文案。策略名 `cardBalanceActivityRecommendStrategy`，场景标 cardRecommendFromOrderList **未加进 ExportRecommendRechargeBizSceneEnum**（仅测试与注释出现），靠 DUCC 场景配置字符串路由 [core:代码分析 2026-11 CardBalanceActivityRecommendStrategy.java:55-706]。

- **零余额过滤**：extMap 固定写 ONLY_QUERY_ZERO_BALANCE_CARD_RECHARGE_INFO=true——构建查活动参数时跳过有正余额的 mid（hasPositiveCardBalance），仅零余额/无卡信息 mid 查活动。**正余额卡不带活动；零余额卡才带关联充值活动**
- **候选卡**：适用本组 SKU∪去重 + 命中本组 targetCardCategory +（正余额 或 有关联充值活动）
- **五级选卡排序**：有余额卡优先于活动卡 → 品牌卡(cardBrandType)优先 → 余额降序（活动卡按活动内最大赠金/本金比降序）→ 本组覆盖 SKU 数 → cardId 最小（数字 ID 左补零 40 位比较）
- **推荐文案/链接模板**：cardRecommendConfigMap（按 cardCategory）+ rechargeRecommendConfigMap（按 subType），占位符 {brandId}/{brandName URL编码}/{balance}/{rechargeAmount}/{totalGiftAmount}；模板空/引用字段缺失/替换后残留 { 均不下发该字段 [core:代码分析 2026-11 RechargeHelper.java:103-299]

##### 跨分堆择一（CrossGroupDedupRuleEnum，2026-11 新增）

- 购物车分组推荐（GroupRecommendRechargeInfoStrategy）新增 `applyCrossGroupDedup`：场景配置 `crossGroupDedupRuleMapForCardType`（key=精确 subType，value=MIN/MAX/RANDOM，非法配置项逐项忽略并 warn）时，收集各组胜出卡 cardCategory 等于该 subType 的分堆（按 RecommendGroupInfo.bucketId 新字段），命中分堆>1 时按规则择一保留（MIN=保留 bucketId 最小、MAX=最大、RANDOM=任取不保证可复现），落败分堆整组从 targetCards 移除
- **无可比较 bucketId 时**（命中分堆 bucketId 全为 null）：**直接 return 不执行该 subType 的去重**（该 subType 各组独立保留），并非退化为任取
- BRD 说『同种卡只推一个坑位』时现状已支持，规则取值枚举 MIN/MAX/RANDOM [core:代码分析 2026-11 GroupRecommendRechargeInfoStrategy.java:159,231-309; CrossGroupDedupRuleEnum.java:20-46; RecommendGroupInfo.java:36-41]

[core:代码分析 ShoppingCardRechargeInfo{Strategy/Simple/QueryAndRecommend/StrictSelect/Check}Strategy.java + CardRightRechargeInfoStrategy.java]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#推档位策略类职责对比表` |

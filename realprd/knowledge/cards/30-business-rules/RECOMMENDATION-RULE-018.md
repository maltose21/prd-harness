---
schema_version: 1
id: RECOMMENDATION-RULE-018
type: business-rule
title: 购物车分堆推卡 vs 即买即用·算法/试金石差异
domain: recommendation
tags:
- 购物车
- 分堆推卡
- 试金石
- 实验分流
- 按卡种过滤
- 选优
- recommendation
- REC-JDG-003
summary: 购物车推卡实验/分流/按卡种过滤/选优的 gap 定性；场景级开关、bean共用≠能力共用、挂点已有只换取值来源。
confidence: tentative
source_refs:
- knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md#L1-L57
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: REC-JDG-003
  legacy_type: judgment
  legacy_path: judgment-cards/cart-group-recommend-vs-jmjy.md
  legacy_line: 1
  legacy_end_line: 57
  last_verified_basis: legacy_index_generated_at
  rule_type: judgment
  trigger: 见原文
  conclusion: 购物车推卡实验/分流/按卡种过滤/选优的 gap 定性；场景级开关、bean共用≠能力共用、挂点已有只换取值来源。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 购物车分堆推卡 vs 即买即用·算法/试金石差异

## 定义
购物车推卡实验/分流/按卡种过滤/选优的 gap 定性；场景级开关、bean共用≠能力共用、挂点已有只换取值来源。

## 结构
---
schema_version: 1
id: REC-JDG-003
type: judgment
title: 购物车分堆推卡 vs 即买即用·算法/试金石差异
domain: recommendation
tags: [购物车, 分堆推卡, 试金石, 实验分流, 按卡种过滤, 选优]
summary: 购物车推卡实验/分流/按卡种过滤/选优的 gap 定性；场景级开关、bean共用≠能力共用、挂点已有只换取值来源。
confidence: code_backed
source_refs:
  - "knowledge/core/recommendation.md#E卡与购物卡推档位核心差异"
last_verified: 2026-12-08
related: [REC-JDG-001]  # 同域推卡：即买即用推档位的上浮/赠金定性
code_refs:
  - symbol: doDecideCalMode
    grep_hint: "doDecideCalMode|supportAlgorithm|getJmjyGroupKey"
---

> ⚠️ **可能过时（2026-11-03 代码同步扫描命中）**：核心断言"购物车分堆 grep 试金石零命中、无实验分流"被推翻——GroupRecommendRechargeInfoStrategy.doBusiness 已接入 filterActivityTypeByExperiment（场景标维度试金石实验过滤活动类型）。引用行号全面漂移（CommonRechargeInfoServiceImpl 约 +734 行变更，doDecideCalMode 重构为 legacy/flagConfig 双路径）。仍成立：supportAlgorithm 默认 false 全仓无置 true。**下次判断前必须回源码复核**，详见 docs/sync-core-report-2026-11-03.md §四。

> ⚠️ **可能过时·场景边界复核（2026-12-08，target=872c5a57a6a189fc1af74974635ebdd4bd82347e）**：`RecommendRechargeBizSceneConfig.java:57-87,163-170` 与 `ShoppingCardRechargeInfoSimpleStrategy.java:92-98,200-216` 显示 SimpleStrategy 新增直接消费 supportAlgorithm 控制算法档查询；若把本卡“购物车”泛化到 SimpleStrategy，旧结论可能误用。本次 diff **未改变 GroupRecommendRechargeInfoStrategy，也无 DUCC 场景→SimpleStrategy 的实际配置证据**，故不宣称“购物车分堆已有算法”，不直接推翻本卡其他断言。下次使用先限定 GroupRecommend 与 Simple 边界；supportAlgorithm 默认 false、GroupRecommend 未接 doDecideCalMode 的已核事实保留。

### 判断卡：购物车分堆推卡 vs 即买即用·算法/试金石差异

> 覆盖判断：购物车推卡/分组推荐类需求，涉及"实验/试金石分流、按卡种过滤、选优"时的 gap 定性（复用/配置/真新增）
> 来源快照：code_ref 依 PRD-2026-031 深查（2026-09-21）/ 沉淀 2026-09-22 / 沉淀自 PRD-2026-031 购物车推卡实验分组的 extract+对抗闸两轮深查
> ⚠️ 代码快照落后当前分支，判"真新增"前若涉及关键改动，仍需回源码复核（见 [[core-sync-lag-risk]] 精神）

#### 现状能力清单（定性依据）

- **购物车推卡（分堆）现状无算法、无试金石分流生效** — `supportAlgorithm` 默认 false 且全仓无置 true；`doDecideCalMode` 首行 `if (!config.getSupportAlgorithm()) return;` 直接返回；`getJmjyGroupKey` 在购物车链路从未执行 → BRD 要"购物车做实验/算法"，定性 **真新增（从零接入分流触发）**
  - 证据：`RecommendRechargeBizSceneConfig.java#126`（默认 false）；`CommonRechargeInfoServiceImpl.java#3282-3284`（闸门）；grep `doDecideCalMode` 全调用方仅 `ShoppingCardRechargeInfoStrategy#121` + `ShoppingCardRechargeInfoCheckStrategy#133`（即买即用家族）；`getJmjyGroupKey` 唯一调用 `CommonRechargeInfoServiceImpl#3321`
  - ⚠️ **doDecideCalMode 的调用方是"即买即用主策略/提单校验"，不是购物车分堆**——`GroupRecommendRechargeInfoStrategy`（购物车分组推荐）grep 试金石零命中

- **"按卡种集合过滤候选、范围外整类剔除"消费逻辑现状已有**（购物车分堆链路）— `GroupRecommendRechargeInfoStrategy#385` `if (!targetCardCategoryForGroup.contains(cardSuitBalanceVo.getCardCategory())) continue;`，集合来源=调用方每堆传入的 `targetCardInfoVoList` → BRD 要"按某维度过滤候选卡种"，消费挂点定性 **复用**，真新增的只是**取值来源**
  - 证据：`GroupRecommendRechargeInfoStrategy.java#385`（过滤）、`#355`（来源映射）、`#324-333`（品牌/品类/E卡语义已存在）

- **"该堆无卡→该堆不推"兜底现状已有** — `GroupRecommendRechargeInfoStrategy#200` `if (CollectionUtils.isEmpty(targetCardsForGroup)) return;` → BRD 要"过滤后无卡不推"，定性 **复用**
  - 证据：`GroupRecommendRechargeInfoStrategy.java#200`

- **"组编号→值"配置形态现状已有**（即买即用）— `SceneCodeAndCalModeMap = Map<组key, calMode>` DUCC 下发 → BRD 要"组编号→某值"配置表，**复用形态思路，但结构不同构**：现状两级（组编号→计算模式→计算版本，且按活动类型分实验名 `actTypeAndTouchstoneNameMap`），新一级直接映射不可套用
  - 证据：`ShoppingCardRecommendTouchstoneConfig.java`（两 map 结构）；`CommonRechargeInfoServiceImpl.java#3307-3332`

- **试金石组编号的兜底语义**：SDK 初始化失败/流量层未配/参数未配/异常统一返回 `defaultGroupKey`（现状调用传 0）——"未命中"与"获取失败"返回值层面不可区分，只能同走现状处理
  - 证据：`TouchstoneUtil.java#31-72`（四路径兜底）；`CommonRechargeInfoServiceImpl.java:3321`（传 0）

#### 常见误判（防跑偏）

- **"策略 bean 共用 = 能力共用"**：`GroupRecommendRechargeInfoStrategy` 与即买即用共用部分基础设施，但**不调用** doDecideCalMode——看到共用 bean 就判"分流可复用"是最大坑（PRD-2026-031 extract v1 栽过：判"分流已跑通可复用"并被呈报 PM，PM 反问"你真的查出来了吗"后代码坐实翻案）。
- **"机制存在 = 该场景生效"**：doDecideCalMode/getJmjyGroupKey 代码链路确实通（即买即用在用），但 `supportAlgorithm` 是**场景级开关**，购物车场景 false=闸门整体空转。判"复用"必须查到"该场景开关值/调用点"，不能停在"方法存在"。
- **"环节级定性"掩盖"挂点已有"**：判"过滤消费逻辑=真新增"前，先查该环节现状是否已有同类消费逻辑（本案 #385 已有按卡种过滤）——真新增的可能只是"取值来源注入"。
- **"对照/兜底组"的表达**：实验矩阵里"对照组走线上现状"与"配全量卡范围的组"可能语义等价（全量=现状）——设计时查配置矩阵有没有两行语义等价，有则提示 PM 合并，别用"显式标记"机制修补结构冗余（031 教训：AI 加"显式全量标记"防缺配耦合，PM 直接合并组消解）。

#### 关联
- Core 全量：[[recommendation]]
- 购物车无算法记忆：[[cart-push-no-algorithm-only-jmjy]]
- 深查铁律：knowledge/process/reality-grounding.md ★深查铁律

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md#L1-L57` |

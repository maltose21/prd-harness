---
schema_version: 1
id: MEALCARD-RULE-008
type: business-rule
title: meal-card · 7. 月卡账户查询与"是否可用月卡"判定
domain: meal-card
tags:
- '7.'
- 月卡账户查询与"是否可用月卡"判定
- meal-card
- meal-card:7. 月卡账户查询与"是否可用月卡"判定
summary: 7. 月卡账户查询与"是否可用月卡"判定 [core:代码分析 CommonRechargeInfoServiceImpl.java queryMonthlyCardAccountSync 行447-452] - queryMonthlyCardAccountSync
  通过 subJsfTaskExecutor 异步…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#7. 月卡账户查询与"是否可用月卡"判定
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:7. 月卡账户查询与"是否可用月卡"判定
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 456
  legacy_end_line: 472
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7. 月卡账户查询与"是否可用月卡"判定
  conclusion: 7. 月卡账户查询与"是否可用月卡"判定 [core:代码分析 CommonRechargeInfoServiceImpl.java queryMonthlyCardAccountSync 行447-452] - queryMonthlyCardAccountSync
    通过 subJsfTaskExecutor 异步…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 7. 月卡账户查询与"是否可用月卡"判定

## 定义
7. 月卡账户查询与"是否可用月卡"判定 [core:代码分析 CommonRechargeInfoServiceImpl.java queryMonthlyCardAccountSync 行447-452] - queryMonthlyCardAccountSync 通过 subJsfTaskExecutor 异步…

## 结构
#### 7. 月卡账户查询与"是否可用月卡"判定

[core:代码分析 CommonRechargeInfoServiceImpl.java queryMonthlyCardAccountSync 行447-452]
- `queryMonthlyCardAccountSync` 通过 `subJsfTaskExecutor` 异步调 `assetEntityServiceRpc.queryAssetEntity(AssetEntityParamDTO{pin})`——月卡账户/次数来自**资产账户系统 AssetEntityService**，仅以 pin 为入参。

[core:代码分析 RechargeHelper.java checkCanUseMonthlyCard 行306-312]
- `checkCanUseMonthlyCard`：`monthlyCanUseMids` 为空→false，否则 true。即"是否可用月卡"取决于是否存在可用于月卡代我充的卡（mid）。

[core:代码分析 RechargeHelper.java filterMonthlyCanUseMids 行1045-1068；2026-12 增量 RechargeHelper.java:1315-1355,2665-2679]
- `monthlyCanUseMids` 集合的基础生成口径（doAfterQueryAllCardInfo 内）：筛"卡是品牌饭卡(1089) 且 子会员类型=月卡代我充(2) 且 有 parentMid 且 mid 非空"的卡；若 `checkMonthlyUsabilityWithFilterRelatedBalance=true`，再排除"关联卡有余额"的 mid。
- **可选活动存在过滤（2026-12 新增）**：场景字段 `monthlyActivityFilterSwitch` 默认 false，null 经 `Boolean.TRUE.equals` 也按关闭。QueryAndRecommend、StrictSelect、MonthlyShoppingCard 三策略在 type 分流后调用过滤；开启时只保留能从 `model.rechargeInfoVos` 以 `subMemberBusinessType=2` 解析出的活动存在 mid，集合为空则全部裁掉。这里读取的是 type=3 购物卡活动分流中的月卡代我充子卡 mid，不是 type=4 的 `monthlyRechargeInfoVos` 券包分流。MonthlyCardRechargeInfoCheckStrategy 本次未接入；运行是否开启仍取决于实际配置，不能由静态代码推定。[core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:158-162、三个策略调用点、RechargeHelper.java:1315-1355,2665-2679，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

[core:代码分析 RechargeHelper.java getMatchActivityTypeEnums 行2077-2093]
- 卡类型→活动类型映射：先由 `supportedRechargeActivityTypeSet`（场景配置的活动 code 集）映射为枚举，再用 `cardTypeSet` 按 `activityTypeEnum.getCardType()`（=subTypeId）过滤。即活动类型须同时满足"场景支持"且"卡类型匹配"。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#7. 月卡账户查询与"是否可用月卡"判定` |

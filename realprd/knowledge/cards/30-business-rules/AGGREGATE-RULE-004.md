---
schema_version: 1
id: AGGREGATE-RULE-004
type: business-rule
title: config-and-rules · 1. 可配置能力（不发版可调）
domain: aggregate
tags:
- '1.'
- 可配置能力
- 不发版可调
- aggregate
- config-and-rules:1. 可配置能力（不发版可调）
summary: 1. 可配置能力（不发版可调） 1.1 降级/查询总开关（MetaData / LAF / DUCC 热更新） 统一机制：开关关闭 → 对应资产类型/来源返回空或 SYSTEM DEGRADATION ，不影响其他资产。降级当成功聚合。
  开关 作用域 关闭时行为 溯源 ------ ------- ---------…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/config-and-rules.md#1. 可配置能力（不发版可调）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: config-and-rules:1. 可配置能力（不发版可调）
  legacy_type: section
  legacy_path: core/_aggregate/config-and-rules.md
  legacy_line: 11
  legacy_end_line: 73
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 可配置能力（不发版可调）
  conclusion: 1. 可配置能力（不发版可调） 1.1 降级/查询总开关（MetaData / LAF / DUCC 热更新） 统一机制：开关关闭 → 对应资产类型/来源返回空或 SYSTEM DEGRADATION ，不影响其他资产。降级当成功聚合。
    开关 作用域 关闭时行为 溯源 ------ ------- ---------…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# config-and-rules · 1. 可配置能力（不发版可调）

## 定义
1. 可配置能力（不发版可调） 1.1 降级/查询总开关（MetaData / LAF / DUCC 热更新） 统一机制：开关关闭 → 对应资产类型/来源返回空或 SYSTEM DEGRADATION ，不影响其他资产。降级当成功聚合。 开关 作用域 关闭时行为 溯源 ------ ------- ---------…

## 结构
#### 1. 可配置能力（不发版可调）

##### 1.1 降级/查询总开关（MetaData / LAF / DUCC 热更新）

> 统一机制：开关关闭 → 对应资产类型/来源返回空或 `SYSTEM_DEGRADATION`，不影响其他资产。降级当成功聚合。

| 开关 | 作用域 | 关闭时行为 | 溯源 |
|------|-------|-----------|------|
| `isQueryShoppingCardSwitch` | 我的卡-汇总总开关 | 汇总策略整体降级 | [core:my-cards.md §八] |
| `isQueryShoppingCardListSwitch` | 我的卡-列表总开关 | 列表策略整体降级 | [core:my-cards.md §八] |
| `isQueryShoppingCardGiftSwitch` | 赠金来源子开关 | 赠金来源降级 | [core:my-cards.md §八] |
| `isQueryShoppingCardExpansionSwitch` | 膨胀金来源子开关 | 膨胀金来源降级（另需 `checkPzjQuery` 才查） | [core:my-cards.md §八] |
| `isQueryTradeBalanceComponent` | 余额组成（转赠次数）查询 | 跳过余额成分查询 | [core:my-cards.md §3.1] |
| `isRecommendShoppingCardRechargeInfoSwitch` | 月卡推档位总开关 | 4 个月卡策略统一降级 | [core:meal-card.md §3] |
| `isQueryMonthlyCardRechargeInfoSwitch` | 月卡档位数据源开关 | 月卡档位查询降级 | [core:meal-card.md] |
| `isXbpAgentOn`（默认 **false**） | 认款 AI 预审总开关 | 关=认款走 XBP_WAITING 不走 AI 预审（初始 flowId=0） | [core:claim-fund.md §13] |
| `claimFundRetryOn`（默认 **true**） | 认款补建 XBP + 积压报警两 Job 总开关 | 关=停"补建XBP"与"积压报警"，异常数据不自动修复 | [core:claim-fund.md §13, §4] |
| `jimDbSwitch`（boolean，默认 **false**，非 0/1 约定） | JimDB 缓存降级/限流开关 | **true 才降级**：打开限流、跳过缓存直查 DB/RPC（增下游压力）；默认 false=不降级 | [core:global.md §降级开关] |
| 资产维度降级开关（E卡/购物卡/膨胀金等） | 全局查询/选卡/用卡 | 对应资产返回空或跳过 | [core:global.md §降级开关] |

##### 1.2 推档位场景配置（RecommendRechargeBizSceneConfig，DUCC 按 bizSceneCode 加载）

> 场景值 `bizSceneCode` 决定加载哪套配置，进而决定支持的活动类型集、走哪套策略、哪些开关。

| 配置项 | 类型 | 作用 | 溯源 |
|-------|------|------|------|
| `supportedRechargeActivityTypeSet` | Set | 本场景支持的充值活动类型集（空则不满足推档前置条件） | [core:recommendation.md §前置条件] |
| `allowPayAmountZero` | Boolean | 是否允许待支付=0 仍推档 | [core:meal-card.md §3] |
| `subMixRecommendBizSceneCodeSet` | Set | 混合推荐子场景集，`CardMixRecommendForPDPStrategy` 必须非空 | [core:recommendation.md §新增配置项] |
| `balanceFloorLimitMapForCardType` | Map | 可再享楼层各卡种余额下限（key=卡 subTypeId） | [core:recommendation.md §可再享楼层] |
| `skipGiftCardCheck` | Boolean | 跳过礼品卡校验，改用预填充结果 | [core:recommendation.md §新增配置项] |
| `needCardInfoForSimpleMode` | Boolean | 简化策略是否返回卡信息 | [core:recommendation.md §新增配置项] |
| `ignoreFee` | Boolean | 忽略费项配置查询（为 true 打 IGNORE_FEE 标记跳过费项查询）；2026-07 新增，推档位与月卡推荐链路共用 | [core:recommendation.md §新增配置项] [core:meal-card.md §3.6] |
| `needQueryMonthlyCredit` | Boolean | 是否查月卡信用充（打 GIFT_CARD_MARK_MONTHLY 标记） | [core:recommendation.md] |
| `sdkRechargeSelectVersion` | Integer | 本仓字段与注释约定：按场景经 JSON 传给到手价 SDK，26→V26、其他/null→最小档；独立于卡中台活动类型版本映射。**外部 SDK 实现与生效待外部源码核实** | [core:recommendation.md §新增配置项] [core:meal-card.md §3.3] |
| `guardRechargeAmountThreshold` | BigDecimal | V26 第二小在候选集时，本金 >= 阈值回退候选集最小本金档；null/<=0 默认 1000 | [core:recommendation.md §新增配置项] |
| `guardGiftRatioThreshold` | BigDecimal | V26 第二小在候选集时，比例 > 阈值回退候选集最小本金档；null/<=0/>1 默认 0.20，合法 (0,1]；与本金门槛任一命中即回退，不二次守门 | [core:recommendation.md §新增配置项] |
| `monthlyActivityFilterSwitch` | Boolean | 默认 false/null 关闭；开启时 QueryAndRecommend/StrictSelect/MonthlyShoppingCard 按活动存在 mid 裁剪可用集，QueryAndRecommend 另剔除无活动月卡卡片；提单校验未接入，实际配置是否开启待运行证据 | [core:meal-card.md §3, §7] |
| `supportAlgorithm` | Boolean | 默认 false；SimpleStrategy 不走 doDecideCalMode，但直接以此控制算法档查询标记，不能等同于主策略试金石分流或已开启 | [core:recommendation.md §新增配置项, §策略对比] |

##### 1.3 档位计算参数（按卡种映射，DUCC 可配）

| 配置项 | 作用 | 溯源 |
|-------|------|------|
| `additionAmount` / `additionAmountMapForCardType[subType]` | 金额上浮额（让档位略高于待支付留余量），按卡种优先取 map。计算金额构造顺序(V2/V101/V102)：payAmount +折扣本金 −本金余额 +折扣子资产 −子资产余额，未勾当前卡再 −卡余额，**末尾才 +additionAmount**（先算净待支付再叠附加额） | [core:recommendation.md §关键计算细节] |
| `realNameValidateAmountMapForCardType[subType]` | 实名未通过时的档位金额门槛（超门槛固定档被过滤 / 贴边档上限压到 min） | [core:recommendation.md §关键计算细节] |
| `rechargeAmountFloor` / `rechargeAmountThreshold` | 贴边档位允许的金额区间 | [core:recommendation.md §关键计算细节] |
| `rewardRate` | 贴边档赠送比例（`赠金 = round(计算金额 × rewardRate ÷ 100)`） | [core:recommendation.md §关键计算细节] |
| `stepFilterFlag` | 档位筛选开关 | [core:recommendation.md §档位筛选开关] |

##### 1.4 阈值/时间参数（LAF）

| 参数 | 默认值 | 作用 | 溯源 |
|------|-------|------|------|
| `exceptionJobStatusPeriod` | 60 秒 | 异常状态订单监控阈值 | [core:global.md §阈值参数] |
| `exceptionJobLongTimeStayPeriod` | 300 秒 | 等待状态长停留告警阈值 | [core:global.md §阈值参数] |
| `balanceFloorLimitMapForCardType` | DUCC 动态配置（**非硬编码** 0.5/1/10） | 可再享楼层候选卡余额下限（key=卡 subTypeId；推卡过滤因子，非展示门槛）。运营可调，改不发版 | [core:recommendation.md §可再享楼层] |
| `THREAD_TIMEOUT`（通用并发） | 1000ms | 查卡/查档位/查月卡账户/批量试算红包等并发子任务获取超时（CommonRechargeInfoServiceImpl 通用常量，核销/回滚 jsfTaskExecutor 亦为 1000ms） | [core:meal-card.md §9] [core:settlement.md §4.3] |
| `THREAD_TIMEOUT`（CheckStrategy 私有） | **100ms** | **仅**提单校验 MonthlyCardRechargeInfoCheckStrategy 并行查两档位策略用——与上方通用 1000ms 是不同类同名常量，**不可混用** | [core:meal-card.md §3.4, §9] |
| 灰度单卡回滚逐路汇合 | **1000ms** | `extMap grayTag=1` 时五路先全部提交，再逐路 future.get；任一空结果/失败/异常/超时使整体 flag=false。仅证明路径存在，不证明灰度已开启 | [core:settlement.md §6.2] |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/config-and-rules.md#1. 可配置能力（不发版可调）` |

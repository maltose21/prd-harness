---
schema_version: 1
id: RECOMMENDATION-RULE-012
type: business-rule
title: recommendation · 档位计算方法（calculate…
domain: recommendation
tags:
- 档位计算方法
- calculateVersion
- 版本分发机制
- recommendation
- recommendation:档位计算方法（calculateVersion 版本分发机制）
summary: 档位计算方法（calculateVersion 版本分发机制） 推档位的"算什么/怎么算"由 calculateVersion （计算方法版本号）决定。每个版本是一个独立计算函数，注册在 RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionM…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#档位计算方法（calculateVersion 版本分发机制）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:档位计算方法（calculateVersion 版本分发机制）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 208
  legacy_end_line: 319
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 档位计算方法（calculateVersion 版本分发机制）
  conclusion: 档位计算方法（calculateVersion 版本分发机制） 推档位的"算什么/怎么算"由 calculateVersion （计算方法版本号）决定。每个版本是一个独立计算函数，注册在 RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionM…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 档位计算方法（calculate…

## 定义
档位计算方法（calculateVersion 版本分发机制） 推档位的"算什么/怎么算"由 calculateVersion （计算方法版本号）决定。每个版本是一个独立计算函数，注册在 RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionM…

## 结构
#### 档位计算方法（calculateVersion 版本分发机制）

> 推档位的"算什么/怎么算"由 `calculateVersion`（计算方法版本号）决定。每个版本是一个独立计算函数，注册在 `RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionMap`（key=版本号，value=计算函数）。同一组策略类共用这套版本库，**具体卡种/场景走哪个版本由配置和试金石实验决定，代码不硬编码卡种↔版本绑定**。

##### 版本号选取优先级（getTargetPriceInfo 内）

1. **入参显式指定** — `targetCardInfoVo.getCalculateVersion()`（按 cardCategory 映射，见 `getCalculateVersionMapForCardType`）非空时，直接用该版本，**优先级最高** [core:代码 CommonRechargeInfoServiceImpl.java#204-206, RechargeHelper.java#1419]
2. **试金石实验结果** — `doDecideCalMode` 命中实验时写入 `targetCalVersion`（按 activityType.code 映射）[core:代码 #3324-3332]
3. **DUCC 场景配置** — 按 `bizSceneCode + activityType.code` 组合 strategyKey 查 `calculateRechargeStrategy` [core:代码 #197-201]
4. **兜底 V0** — 找不到策略时回退版本0（返回全部档位不计算）[core:代码 #207-211]
5. **特殊：算法外调标记** — `calculateVersion == ALGORITHM_CAL_MARK_VERSION(=1024)` 时不走本地计算函数，改走 `getTargetPriceInfoWithAlgorithm` 实时调 `algorithmRpc.calPrinceInfo` 外部算法服务 [core:代码 #143, #3239-3243, #266-271]
6. **E卡即买即用强制覆盖（2026-11 新增，插在 checkNeedUseDefaultVersion 之后、分派之前）** — E卡即买即用（ECARD_NORMAL_RECHARGE）且档位非空时，`overrideVersionForEcardJmjy` **无条件把 calculateVersion 强制改为 20**，完全接管不依赖 DUCC 实验选版本、不走静态表。注意：该覆盖发生在 checkNeedUseDefaultVersion 的『新人/加榜活动强制回退』判定之后，因此**该回退对 E卡即买即用场景失效**（无论实验/配置选了什么、是否触发回退，最终都走 V20）[core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3366-3400, 3445]

##### 四类计算策略（按代码行为归并）

| 计算策略 | 代表版本 | 核心行为 | 返回档位数 |
|---------|---------|---------|-----------|
| **固定档位（取最接近）** | V1/V2/V5/V8/V14/V15 | 从激励/礼品卡返回的固定档位里，过滤无赠金档位，选"本金+赠金 ≥ 计算金额 且 充值金额最小"的一档 | 1 张 |
| **固定档位（返回全部/筛选）** | V0/V3/V4/V9/V25 | V0 原样返回全部；V3 按金额上限/实名/本金余额上限多重过滤后返回多档；V4 仅保留有赠金档位；V25 保留正赠金档或 `rechargePriceType=3` 算法档，保持原顺序且不改金额，算法档赠金 null/0/负数也保留 | 多张 |
| **贴边档位（algorithm 计算）** | V12/V16/V101/V102 | 取贴边策略档位（`getWeitPrice`/`getAlgorithmPrice`），按比例实时算赠金，金额贴合待支付额 | 1 张 |
| **算法外调（实时 RPC）** | 1024 | 调外部算法服务 `algorithmRpc.calPrinceInfo` 返回算法定档 | 由算法决定 |
| **动态档位版本族（2026-11 新增）** | V19/V21/V22/V23/V24 | 按活动下发的左右区间动态选档 + 本金上浮比例实时计算，共用『标签过滤→算法档区间命中→固定兜底』骨架，差异在余额扣减口径与本金取整单位/方向（详见下节） | 1 张 |
| **E卡本地决策（独立 bean）** | V20 | E卡即买即用专用：不再依赖 promotion 侧过滤，SDK 拿全量 rule 本地六步决策链（详见"E卡 V20 本地决策算法"节） | 1 张 |
| **月卡升档选档（2026-12 新增）** | V26 | 在符合活动、代我充、赠金、实名与覆盖条件的候选集外，另以全部有赠金且支持代我充档计算赠金比例并取第二小；再按候选归属和双守门决定是否回退候选集最小本金档 | 空或 1 张 |

- **V25 注册与过滤边界（2026-12 新增）**：静态表新增 `25→getTargetPriceInfoV25`。V4 原规则不变；V25 条件为 `totalGiftAmount>0 || rechargePriceType=ALGORITHM_CAL_PRICE_TYPE(3)`，仅过滤不改金额或顺序，算法档即使赠金为 null/0/负数也保留。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:161-162,570-579，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

##### 关键计算细节

- **金额上浮（additionAmount）**：几乎所有版本在选档前都执行 `calculatedAmount += additionAmount`。上浮额优先取 `additionAmountMapForCardType[subType]`（按卡种），无则取全局 `additionAmount`。作用是让推出的档位略高于实际待支付额，留出余量。计算金额（calculatedAmount）构造顺序（V2/V101/V102）：payAmount +折扣本金 −本金余额 +折扣子资产 −子资产余额，未勾当前卡再 −卡余额，末尾才 +additionAmount（先算净待支付、再叠加附加额）[core:代码 V1#169-174, V2#259-264 等]
- **贴边档位计算公式**（V12/V16/V101/V102/`generateAlgorithmRechargePriceInfo`）：
  - `rechargeAmount = round(待支付计算金额)`（`round = setScale(0, ROUND_HALF_UP)`，取整到元）
  - `totalGiftAmount = round(待支付计算金额 × rewardRate ÷ 100)`（rewardRate=赠送比例）
  - 仅当计算金额落在 `[rechargeAmountFloor, rechargeAmountThreshold]` 贴边区间内 **且赠金>0** 才返回 [core:代码 #974-985, #1530-1560]
- **新人差异化**（V12/V16/V101/V102，靠 `checkIsNewMember` 判定）：
  - 新人：优先返回**最小固定档位**（满足"余额+最小档本赠金 ≥ 待支付"时）；V102 新人取固定档位与算法下限档混排后的最小档
  - 非新人：只走贴边档位；V16 非新人贴边不满足则不推
- **实名未通过的档位压制**：未通过实名且配置了 `realNameValidateAmountMapForCardType[subType]` 门槛时，超过门槛的固定档位被过滤；贴边/算法档位则把上限 `rechargeAmountThreshold` 压到 `min(原阈值, 实名门槛)` [core:代码 V2#282-296, #258-265]
- **算法档位标记**：档位对象里 `rechargePriceType == ALGORITHM_CAL_PRICE_TYPE(=3)` 表示该档是算法档；V2/V12/V101/V102 在筛固定档时会显式跳过算法档 [core:代码 Constants.java#254, V2#267-273]
- **月卡专用版本（V10/V13）**：仅返回 `supportCreditRecharge=true`（支持代我充）的档位；互斥卡有余额时返回空；V13 在所有档位都无法覆盖时返回最大档 [core:代码 #772-1111]
- **V26 月卡升档选档（2026-12 新增）**：静态表注册 `26→getTargetPriceInfoV26`，活动须 `supportMonthlyCard=true`。候选档须同时支持代我充、赠金>0、通过实名门槛且本赠金覆盖计算金额；候选集为空直接返回空，**不走 V13 最大档兜底**。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:166-167,1237-1389，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
  - **排序范围不等于候选集**：从全部档位中取有赠金且支持代我充的档，按 `gift/(recharge+gift)` 以 scale=4、HALF_EVEN 计算比例，BigDecimal.compareTo 去重后升序取第二小；只有一个比例时取唯一值，同比例档取本金最小者。
  - **回退与守门**：第二小不在候选集时直接回退候选集最小本金档并跳过守门；第二小在候选集时才执行双守门，本金 >= `guardRechargeAmountThreshold` 或比例 > `guardGiftRatioThreshold` 任一命中即回退候选集最小本金档，不二次守门。阈值默认与非法值处理见"新增配置项"。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:1364-1380,1404-1457,1471-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **可再享楼层版本（V17）**：不校验赠金/实名，仅按"待支付-余额"找大于该金额的最小档，超最大档返回最大档，低于最小档返回最小档 [core:代码 #1699-1757]
- **最大折扣力度版本（V18，2026-07 新增）**：只从**有赠金**的档位里选（无赠金档位、本金≤0、本金+赠金≤0 的档位先过滤掉），逐档算「折扣力度 = 本金 ÷（本金+赠金），scale=10 HALF_UP」取力度**最大**的一档；若多档力度并列，取其中**充值本金最低**的一档。不校验实名、不做金额贴合，纯按力度择优返回单档 [core:代码 #1774-1826, 注册 #94-95 version=18]

##### E卡 V20 本地决策算法（2026-11 新增，EcardJmjyV20Service）

> E卡即买即用推档位的本地决策版本。`calculateVersion=20` 时 `calculateRechargeInfoWithTarget`/`getTargetPriceInfo` 直接调 bean（与 ALGORITHM_CAL_MARK_VERSION=1024 同一分派模式），**不走 calculateRechargeMethodVersionMap 静态表**（V20 已迁出静态表；动态版本族注册 19/21/22/23/24，目标快照另注册 V25/V26）。E卡即买即用场景被 overrideVersionForEcardJmjy 无条件强制为 20（见版本号选取优先级第6条）。配套变化：E卡档位查询策略改为全量 rule 透传——promotion 侧不再做 AB/新老用户过滤，新老用户 rule 混合下发，SDK 拿全量自己决策（见"E卡档位查询"节）。

**六步决策链**（按序过滤后排序取首条）[core:代码分析 2026-11 EcardJmjyV20Service.java:75,99,251,426,595; CommonRechargeInfoServiceImpl.java:233,3374,3386,3445]：

1. **新老用户提取**：从 batchValidUser 结果提取 isNew（E卡 historyOrderNo=0/空那条的 validNew）与 historyOrderHitMap（1/2/3/4 命中 map；0/1/2/3 全未命中时兜底置 4=true，即『4单及以上』）
2. **userType 过滤**：按 extMap `jmjy2.userType`（1=新用户保留当 isNew=true，2=老用户）
3. **AB 实验过滤**：按 experimentId/experimentGroupId 过滤（TouchstoneUtil.getEJmjyGroupKey 分桶，单请求内同实验只分桶一次，配置缺失按组0）
4. **金额区间**：payAmount ∈ [lowAmount(缺省0), limitAmount(缺省999999999)]
5. **crowd 三元组**（fundStrategyType=crowd 时）：frequencyPeriod/frequencyCount/historyOrderNo 均为 CSV 集合，任一 period∈集合 且用户次数命中 countSet（含 15=『15次及以上』哨兵）且 historySet 与命中 map 有交集；fixed/null 直接通过
6. **排序取首条**：upGiveRate 升序 → rate 升序 → rechargeAmount(缺省999999) → ruleId 升序

**命中后计算**（buildFinalPriceInfo）：

- **memberType=1 固定档**：透传（待支付>充值本金则不推，实名未过超门槛过滤）
- **memberType=2/5 贴边/上浮**：`rechargeAmount = round(payAmount × (1 + upGiveRate ÷ 100))`（upGiveRate 从 extMap `jmjy2.upGiveRate` 取，百分数口径，÷100 scale=4 ROUND_DOWN）；`totalGiftAmount = round(rechargeAmount × rate ÷ 100, 1)`（rate=OrderGiftInfo.rewardRate，百分数口径，÷100 scale=4 ROUND_DOWN——注意 Strategy 注释称 rate 已是小数，以代码行为为准即百分数）
- **过滤**：本金超 rechargeAmountUpLimitMapForCardType 上限、不在 [floor,threshold] 区间、赠金≤0、小于 minGiveAmountMapForCardType（各卡类型最小赠金）均不推；实名未过时 threshold 压到 min(实名门槛, threshold)
- **memberType=3 算法 RPC**：trim 成单 priceInfo 后桥接 `rechargeInfoService.getTargetPriceInfoWithAlgorithm`
- 多条命中排序后取 result.get(0) 单档返回
- **多选开关**：DUCC `ecard_jmjy_uplift_multiselect_enable`（MetaData 默认 true）**当前仅灰度/日志用，不改变语义**（只进 debug 日志），matchCrowdIfNeeded 对单值/多值均正确

> BRD 定性参考：『E卡上浮/人群规则』类需求现状已有完整本地决策能力（新老用户/AB/周期频次/历史单数/上浮比例/最小赠金/实名压制/档位上限全链路），且 E卡即买即用已强制走 V20——定性为『复用』而非『真新增』。

**E卡档位查询配套变化（QueryGiftCardPromotionInfoStrategy）** [core:代码分析 2026-11 QueryGiftCardPromotionInfoStrategy.java:108-330; MyGiftCardServiceRpcImpl.java:1186,1289-1296; JmjyUpliftConstants.java:44-77]：

- `transferRechargeInfoVoList` 重写：不再组装单条匹配档位，把 promotion 侧下发**全量 rule**（新老用户 rule 混合）逐条组装，决策字段透传到 RechargePriceInfo.extMap 共 9 个 key：`jmjy2.userType/experimentId/experimentGroupId/fundStrategyType/frequencyPeriod/frequencyCount/historyOrderNo/upGiveRate/rate`（JmjyUpliftConstants）
- 入参新增透传 userInfoVo（pin/userLevel/totalScore/flagInfo/extendMap/tags/scoreMemberLevel）；EJmjyGiveExt 本次新增 8 个透传字段（userType/experimentId/experimentGroupId/fundStrategyType/upGiveRate/frequencyPeriod/frequencyCount/historyOrderNo）
- transferAmountCalcType 映射：1→1；2/3/5→3（贴边/算法/上浮均按 ALGORITHM_GIFT_TYPE 比例计算）
- 『谁能配多套 E卡规则』的过滤边界从 promotion 侧移到卡中台 V20+配置

##### 动态档位版本族（2026-11 新增：V19/V21/V22/V23/V24）

> 静态表 `calculateRechargeMethodVersionMap` 注册 19/21/22/23/24（注释明确 V20 迁独立 bean 不注册）。动态档位指活动下发档位带左右区间字段 + 本金上浮比例，共用『标签过滤→算法档区间命中→固定兜底』骨架，差异只在余额扣减口径与本金取整单位/方向。**BRD 问『某卡种动态档位』时精确对号：V19=超市卡商详可再享、V21=E卡简化版、V22=图书卡、V23=健康卡、V24=超市卡，不能拿 V24 答图书卡。** [core:代码分析 2026-11 RechargeInfoCalculateMethodHelper.java:142-151,1424,2024,2078,2130,2182,2271,2346,2426]

- **V19 超市卡商详可再享楼层**（#1424）：差值=payAmount−余额(未勾当前卡时)+additionAmount；候选须有左右区间字段+过实名门槛，**无赠金档保留参与区间划分、不前置过滤**；按 leftInterval 升序，diff≤最低档左界（含≤0）→最低档，diff>最高档右界→最高档，**区间 (l,r] 左开右闭**命中，落空隙不推；命中档向上顺延第一个有赠金档，以上均无赠金不推。与 V14 差异：diff≤0 仍参与选档、整体取消『本赠金覆盖差值』过滤（V14 有该过滤）
- **V21 E卡简化版**（#2024）：按 extMap userType 过滤（isNew 从 batchValidUser E卡 historyOrderNo=0 提取）+非固定档须有 rewardRate 的 OrderGiftInfo，`totalGiftAmount = round(rechargeAmountFloor × rate ÷ 100, 1)` 回填
- **V22 图书卡（#2078）/ V23 健康卡（#2130）**：已选卡全部余额修正基准金额（+折扣本金−本金余额+折扣子资产−子资产余额），diff≤0 不推；算法档命中走 fillDynamicTierAmounts——V22 本金向上取整到**元**（unit=1 CEILING）赠金 HALF_UP 到元，V23 本金向上取整到**十元**（unit=10 CEILING）赠金 HALF_UP 到元；未命中算法档走 selectFixedTierBySmallestPrincipal 固定兜底（与 V2 一致：赠金>0、未超实名门槛、本赠金覆盖差值中取本金最小档）
- **V24 超市卡**（#2182）：沿用 V14 仅未勾当前卡扣余额，动态本金赠金均 HALF_UP 到元；固定兜底对齐 V14：赠金>0/实名/区间非空/本赠金覆盖差值，左开右闭命中后命中档覆盖先命中档
- **共用候选筛选 selectDynamicTierCandidate**（#2271）：实名可见性 realNameStrategy（null/0 不限、1 仅已实名、2 仅未实名）→ 实验标签 strategyId 须与活动 touchstoneParamValue **精确相等** → 客群 tierCustomerType=13 须 crowdPoolMatchResult 明确 true（空/缺失/非 true 一律过滤）→ 非算法档收集为固定候选、算法档 **(l,r] 左开右闭**命中即返回
- **共用金额回填 fillDynamicTierAmounts**（#2346）：本金 = calculatedAmount × (1 + rechargeUpliftRatio ÷ 100) ÷ unit (scale=0) × unit；再过未实名门槛、(floor, threshold] **左开右闭**上下限；赠金 = 本金 × rewardRate ÷100 HALF_UP scale=0 且 >0；折扣展示 extMap DISCOUNT_RATE = 本金 ÷(本金+赠金) scale=2 HALF_DOWN

##### 档位对象新增字段与档位类型扩展（2026-11）

- **档位 6 个新字段全链路透传**：rechargeUpliftRatio（本金上浮比例，百分数，动态档位必需）、realNameStrategy（0/1/2 实名可见策略）、strategyId（须与活动 touchstoneParamValue 精确相等）、tierCustomerType（仅 13 要求命中人群池）、tierCrowdPoolId；RechargeInfoVo 新增 touchstoneParamValue（活动级试金石命中值）。RPC 转换（MyGiftCardServiceRpcImpl→CardRechargeInfoConvertHelper→export RechargePriceInfo）均同步拷贝 [core:代码分析 2026-11 RechargePriceInfo.java:39-60,148-165; RechargeInfoVo.java:149-177; MyGiftCardServiceRpcImpl.java:337-341,397-421]
- **档位类型枚举扩展**：rechargePriceType 现为 1固定/2自定义/3算法/4动态固定档（DYNAMIC_FIXED_AMOUNT_GIFT_TYPE=4，语义『算法查询准入、固定金额推荐』）/5上浮（UP_PRICE_TYPE=5）[core:代码分析 2026-11 Constants.java:258,261,273,279,302]
- **提单匹配算法档判定**：getOrGenerateRechargePrice（RechargeHelper#2907）由 type∈{3,2} 扩为 **{3,2,5}** [core:代码分析 2026-11 RechargeHelper.java:2907-2924]
- **算法查询档位类型集合**：由 {1,2,3} 扩为 **{1,2,3,4}**（needQueryAlgorithmRechargeInfo=true 时同时请求动态档与 type=4 固定档）[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java:397-400,416-421]
- **档位计算上下文第三维**：CalculateStrategyParams/RechargeInfoRecommendModel 新增 crowdPoolMatchResult（Map<池ID,Boolean>，仅明确 true 表示命中）+ monthlyUsageResult（月卡计次挂载点）；calculateRechargeInfoWithTarget/calculateRechargeInfo 均回填 [core:代码分析 2026-11 RechargeInfoCalculateMethodHelper.java:62-94; RechargeHelper.java:890-1130; CommonRechargeInfoServiceImpl.java:1854-1870,3379-3383]

##### 档位人群池圈人（2026-11 新增）

> 档位可按人群池圈人（tierCustomerType=13 时要求命中）。链路（ShoppingCardRechargeInfoStrategy）[core:代码分析 2026-11 IRuleMatchServiceRpc.java:26; RuleMatchServiceRpcImpl.java:54-78; CommonRechargeInfoServiceImpl.java:3691-3782; ShoppingCardRechargeInfoStrategy.java:106-170]：

- 查卡前在线程池提交人群池查询（池列表来自本次准入活动并集去空去重），查卡+查活动完成后主线程汇合（THREAD_TIMEOUT 超时，异常写空 Map）
- **已提交查询但汇合为空=获取失败**，提前终止推荐返回『获取人群池结果流程异常』；**未提交（未配置池/参数缺失）不视为失败**，按未命中继续
- 档位消费侧：tierCustomerType=13 且 tierCrowdPoolId 空/结果缺失/非 true 一律过滤（未命中即过滤，非失败）
- DUCC：场景配置 needQueryCrowdPool（默认 false）+ MetaData.shoppingCardRechargeCrowdPoolMap（活动类型code→池ID列表）
- BRD 定性参考：『按人群池推档位』现状=配置+链路已具备，属复用；『新增人群维度』才是产品取舍

##### 场景标实验过滤活动类型（filterActivityTypeByExperiment，2026-11 新增）

- 场景配置含 TouchstoneExperimentConfig（layerName+paramKey 均非空白才启用）时，取实验参数串按英文逗号切分（每段 trim、滤空、去重），与 supportedRechargeActivityTypeSet 求交集；**实验未启用/试金石失败/实验串为空均返回配置集合原样**（防御性拷贝，失败不缩范围）
- GroupRecommendRechargeInfoStrategy 已接入：活动类型集合由『配置集合』改为『实验过滤后集合』再走 B-Pin 屏蔽
- 用途：同一 DUCC 场景标可通过试金石实验动态收窄可推活动类型（如灰度某新活动类型），实验故障不阻断存量链路 [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3973-4055; GroupRecommendRechargeInfoStrategy.java:100-105; TouchstoneExperimentConfig.java:29]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#档位计算方法（calculateVersion 版本分发机制）` |

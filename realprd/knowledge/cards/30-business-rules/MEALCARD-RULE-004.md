---
schema_version: 1
id: MEALCARD-RULE-004
type: business-rule
title: meal-card · 3. 月卡推档位策略体系（4 个 Mont…
domain: meal-card
tags:
- '3.'
- 月卡推档位策略体系
- '4'
- 个
- Monthly*
- 策略类
- meal-card
- meal-card:3. 月卡推档位策略体系（4 个 Monthly* 策略类）
summary: 3. 月卡推档位策略体系（4 个 Monthly 策略类） 四个策略均继承 AbstractCommonStrategy<Result<RecommendRechargeInfoResult , RecommendRechargeInfoParam
  ，注入 RechargeInfoService ，降级开关统一为 !…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#3. 月卡推档位策略体系（4 个 Monthly* 策略类）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:3. 月卡推档位策略体系（4 个 Monthly* 策略类）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 186
  legacy_end_line: 371
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 月卡推档位策略体系（4 个 Monthly* 策略类）
  conclusion: 3. 月卡推档位策略体系（4 个 Monthly 策略类） 四个策略均继承 AbstractCommonStrategy<Result<RecommendRechargeInfoResult , RecommendRechargeInfoParam
    ，注入 RechargeInfoService ，降级开关统一为 !…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 3. 月卡推档位策略体系（4 个 Mont…

## 定义
3. 月卡推档位策略体系（4 个 Monthly 策略类） 四个策略均继承 AbstractCommonStrategy<Result<RecommendRechargeInfoResult , RecommendRechargeInfoParam ，注入 RechargeInfoService ，降级开关统一为 !…

## 结构
#### 3. 月卡推档位策略体系（4 个 Monthly* 策略类）

四个策略均继承 `AbstractCommonStrategy<Result<RecommendRechargeInfoResult>, RecommendRechargeInfoParam>`，注入 `RechargeInfoService`，降级开关统一为 `!metaData.isRecommendShoppingCardRechargeInfoSwitch()`。职责区别如下：

| 策略类 | 业务定位 | 入参强校验差异 | 是否查红包试算 | 是否模拟勾选试算 | 创建日期 |
|--------|---------|----------------|----------------|------------------|---------|
| MonthlyCardRechargeInfoQueryAndRecommendStrategy | 查询+推荐（返回卡列表+档位+月卡推荐） | 不强校验 riskInfo/orderExt；**无入参屏蔽规则(checkBlockRule)** | 是（批量试算红包） | 否 | 2026/1/27 |
| MonthlyCardRechargeInfoStrictSelectStrategy | 严选（结算严格选卡试算） | 强校验 riskInfo+orderExt；屏蔽规则命中→`needRecommendRecharge=false` 但流程继续 | 是 | 是（selectVirtualCardMix） | 2026/1/29 |
| MonthlyShoppingCardRechargeInfoStrategy | 月卡+品牌饭卡混合即买即用推荐+试算 | 强校验 riskInfo+orderExt | 否（跳过风控，礼品卡check内部含风控） | 是（月卡即买即用试算一单回本） | 2026/2/3 |
| MonthlyCardRechargeInfoCheckStrategy | 提单前校验（档位/赠金一致性校验） | 强校验 rechargeStepInfoVos+selectVirtualCards | 否 | 否 | 2026/2/4 |

##### 3.1 MonthlyShoppingCardRechargeInfoStrategy（月卡购物卡混合推荐）

[core:代码分析 MonthlyShoppingCardRechargeInfoStrategy.java doBusiness 行65-224；2026-12 活动过滤 MonthlyShoppingCardRechargeInfoStrategy.java:162-167、RechargeHelper.java:1315-1355,2665-2679，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

主流程（命中任一前置失败即返回空结果对象，subMsg 带原因）：
1. **场景配置（Step 0）**：`metaData.getRecommendRechargeBizSceneConfig(bizSceneCode, pin)`，配置或 `supportedRechargeActivityTypeSet` 为空 → "未获取到该场景配置"（行74-80）
2. **无待支付金额拦截**：`payAmount<=0` 且 `!allowPayAmountZero` → "无待支付金额，不推荐档位"（行82-85）
3. **入参屏蔽规则（Step 1）**：`RechargeHelper.checkBlockRule`（ducc QL 规则），命中 → 空（行88-93）
4. **卡类型→活动类型筛选（Step 2）**：`getMatchActivityTypeEnums`（按卡类型过滤支持的活动类型），空 → "未获取到该卡类型场景配置"；再 `filterBPinBlockActivityType`（按 B 端 pin 屏蔽），空 → "无匹配卡类型或所有卡类型均命中Bpin屏蔽逻辑"（行96-106）
5. **查卡 + 查月卡账户（Step 3，并发）**：`queryMonthlyCardAccountSync`（异步查月卡账户）+ `queryCardsForSku`（调 e 卡推荐卡接口查 SKU 可用卡，**多张取第一个**）。查卡空 → "调用礼品卡未查询到可推荐卡"（行108-126）；月卡账户结果 `!isFinish` → "调用账务系统获取月卡信息异常"（行130-135）
6. **指定 mid 筛选**：`decideCardRecommendAndRefreshModel`，`activityTypeMidMap` 空 → 返回 model.errorMsg（行139-142）
7. **是否可用月卡**：`checkCanUseMonthlyCard` → `setNeedMonthlyRecharge(true)`（行144-146）。`monthlyActivityFilterSwitch=true` 时先按活动存在 mid 裁剪 `monthlyCanUseMids`，空集全部裁掉；默认 false/null 不启用，不能由静态代码推定 DUCC 已开启
8. **查档位（Step 3.2）**：`queryRechargeInfo`，空 → errorMsg="调用激励查询档位结果为空"；`doMatchAndFilterRechargeInfoResult`（入参指定活动过滤）、`doMatchAndFilterRechargePriceResult`（入参指定档位过滤），过滤后空 → 空结果（行149-162）
9. **档位计算（Step 4）**：`calculateRechargeInfoWithTarget`。当结果仅 1 条且 `monthlyBrandMealCardMixRecommend=true` → 用 `mixRecommendCalculateMethodVersionMap` 再算一次混合推荐；否则 `rechargeInfoVos` 置空（行166-174）。`doMonthlyCardRecommend` 处理月卡推荐（行176）
10. **验资（Step 5，并发）**：`validateRechargeInfo`（本金校验+赠金发放，有一个不过即空）。`buildMonthlyCardRecommendVo`。验资后档位与月卡 mid 映射均空 → "未通过卡和红包验资接口校验"（行180-187）
11. **模拟勾选试算（Step 6）**：仅当 `monthlyRechargeAndUseAmountCanUseMids` 与 `monthlyRechargeInfoVos` 都非空时，构造 `SelectMonthlyRechargeStepInfoVos` 调 `selectVirtualCardMix` 试算（一单回本），结果 null → "模拟试算失败"（行189-197）
12. **结果组装**：直接充档位返回时（`monthlyBrandMealCardMixRecommend && size==1 && (monthlyCanUseMids 空 || 已有月卡即买即用推荐)`）调 `getRechargeInfoVosWithoutCredit` **抹去 supportCreditRecharge / supportMonthlyCard 标识**（行202-207, 228-242）；`mergeSelectResultIntoRecommendRechargeVo`，set `monthlyCardRecommendVo`（行208-210）

查档位扩展参数 `getRechargeInfoQueryParamExt`（行297-318）：`QUERY_MULTI_RECHARGE_INFO=true`（激励新接口）、`RECHARGE_INFO_ESCAPE_RISK_CONTROL=true`（跳过风控，礼品卡 check 内部已含风控）、`RECHARGE_SOURCE=FOR_JSY`、当 `!FUNCTION_MARK_QUERY_CREDIT_MEAL_BRAND` 时 `JUST_QUERY_ACTIVITY_BINDING_MEAL_BRAND_RECHARGE_INFO=true`（**结算不传信用饭卡标时返回原始普通饭卡活动，不返回聚合结构**）、`RECHARGE_INFO_QUERY_OPEN_CARD_INFO=true`、`RECHARGE_INFO_QUERY_MONTHLY=true`

##### 3.2 MonthlyCardRechargeInfoQueryAndRecommendStrategy（查询+推荐）

[core:代码分析 MonthlyCardRechargeInfoQueryAndRecommendStrategy.java doBusiness 行57-192]

与 3.1 的关键区别：
- **无 checkBlockRule（入参屏蔽规则）步骤**；checkParam 不强校验 riskInfoVo/orderExtVo（行50-55），用 `RechargeHelper.handleOrderExt(param)` 补 orderExt（行63）
- **查红包**：`getHongBaoBatchSelectResultSync`（并发批量试算红包，按 skuUUid 维度返回可用/不可用红包），`!isFinish` → "批量试算获取sku可用红包异常"（行138-148），`mergeHongBaoAbilityInfoIntoResult`
- **活动过滤与卡列表出参（2026-12 变更）**：`monthlyActivityFilterSwitch=true` 时，先将 `monthlyCanUseMids` 与活动存在 mid 求交集；随后仅对 `cardCategory=1089 && subMemberBusinessType=2` 的卡，若 mid 不在活动存在集合就从 `cardSuitBalanceList` 原地移除，其他卡不动。因此原“返回完整卡列表”只在未开启该过滤时成立。此卡片剔除仅在 QueryAndRecommend 确认，不能推广到 StrictSelect/MonthlyShoppingCard；默认 false/null 均关闭。[core:代码分析 2026-12 MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:139-142,156-160,219-247、RechargeHelper.java:1315-1355,2665-2679，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **月卡信息返回**：`checkCanUseMonthlyCard` 时构造 `MonthlyCardRecommendVo`（含 monthlyCardAccount + recommendMonthlyCardRechargeVo，后者的 rechargeInfoVoList=monthlyRechargeInfoVos）（行155-164）
- **到手价配置**：实名未通过(`realNameNoPass`)→`needValidateRealNameAmount=true`；构造 `FinalPriceCalConfig`（feeAvailableInfoList、hongBaoSupportFeeTypeList=shoppingCardFeeType、bjBalanceLimitForCardType、forzenHongBaoEndTimeMap、hongbaoExtJson）写入 extMap 的 `FINAL_PRICE_SDK_CONFIG`（行166-180）。2026-12 起 `FinalPriceCalConfig` 新增 `extMap`，本策略把 `cardQueryResultVo.extMap` 放入该配置；外部 SDK 的消费语义待外部源码另证。[core:代码分析 2026-12 RechargeHelper.java:881-890、MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:174-188，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- 查档位扩展参数额外含 `BLOCK_MONTHLY_RECHARGE_COUPON_QUERY=true`（**不需要获取月卡活动的赠券信息**）；且仅当 riskInfoVo 或 eid 为空才设 `RECHARGE_INFO_ESCAPE_RISK_CONTROL=true`（行199-225）

##### 3.3 MonthlyCardRechargeInfoStrictSelectStrategy（严选）

[core:代码分析 MonthlyCardRechargeInfoStrictSelectStrategy.java doBusiness 行60-211]

与 3.1 的关键区别：
- **屏蔽规则命中不直接返回空**：`checkBlockRule` 失败 → `recommendRechargeInfo=Boolean.FALSE`，但流程继续（仅不推荐档位）（行83-88）
- model 构建带 `needRecommendRecharge=recommendRechargeInfo`、`useSdkResultForMonthly=Boolean.TRUE`（行104-112）
- **红包可用性校验更严**：`!needNotCheckHongbaoAbility && hongBao 结果为空` → "红包可用性校验异常"（行158-160）
- `doMonthlyCardRecommend(model, recommendResult, finalPriceCalConfig)` 传入到手价配置；**不支持档位混合推荐**，强制 `rechargeInfoVos` 置空（行174-176）
- **活动过滤与到手价扩展（2026-12 变更）**：`monthlyActivityFilterSwitch=true` 时本策略同样按活动存在 mid 裁剪 `monthlyCanUseMids`，但没有 QueryAndRecommend 的卡片出参剔除。`FinalPriceCalConfig.extMap` 接收 `cardQueryResultVo.extMap`；其他未改策略不能据此推定透传。[core:代码分析 2026-12 MonthlyCardRechargeInfoStrictSelectStrategy.java:151-155,166-176，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- 仅当 `monthlyMidRechargeInfoMap` 非空才 `validateRechargeInfo`；验资后空 → "未通过卡和红包验资接口校验"（行179-185）
- 末尾 `selectVirtualCardMix` 模拟勾选（有余额或有档位需勾选才试算）（行191）

**到手价 SDK 选档字段（2026-12 新增，外部行为待证）**：本仓 `RecommendRechargeBizSceneConfig` 新增 `Integer sdkRechargeSelectVersion` 标量，独立于卡中台 `calculateMethodVersionMapForActivityType`。源码注释约定该字段经 JSON 传给 giftcard.export.sdk，26 选择 V26、null/其他值走最小档；这里只确认字段和注释契约，**外部 SDK 是否实现或生效须读取对应版本源码，当前不得作为 confirmed 外部行为**。[core:代码分析 2026-12 RecommendRechargeBizSceneConfig.java:57-68，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e；tentative=外部 SDK 路由]

##### 3.4 MonthlyCardRechargeInfoCheckStrategy（提单前校验）

[core:代码分析 MonthlyCardRechargeInfoCheckStrategy.java doBusiness 行118-255]

定位：用户提单前，对前端回传的"已选档位/月卡档位"与卡中台实时查得的档位做**一致性校验**，校验失败阻止提单。失败统一 `buildNotFinish(FAIL)`（与推荐类策略 `buildFinish(SUCCESS)+空结果` 不同）。

checkParam（行95-116）：强校验 businessEnvVO、riskInfoVo、orderExtVo、products、`rechargeStepInfoVos`、`selectVirtualCards`；若 `monthlyCardRecommendCheckVo.monthlyRechargeStepInfoVos` 非空，逐条校验 `type`、`rechargeAmount`、`rechargeLimit`、`validityPeriodDays` 非空。

主流程：
1. `handleMonthlyParam`：对 `monthlyCardForCreditRechargeCardSelectVos` 和 `recommendMonthlyCardForCreditRechargeCardSelectInfos` 内的档位 `setMonthlyCardEnabled(true)`（行264-281）
2. 场景配置/无待支付/屏蔽规则/卡类型筛选（同推荐类，但失败用 `buildNotFinish`；filterBPin 全屏蔽时例外地用 `buildFinish(SUCCESS)` 返回空，行152-154）
3. 构造三类待校验档位映射：普通档位 `rechargeStepInfoVoMap`、月卡信用档位 `monthlyCreditRechargeStepInfoVoMap`、月卡即买即用 `monthlyRechargeStepInfoVos`（行156-158）
4. 查卡(checkMode=true)+查月卡账户；查卡空→"调用礼品卡未查询到可推荐卡"，账户异常→"调用账务系统获取月卡信息异常"（行169-183）
5. **查档位（私有 queryRechargeInfo，行585-627）**：通过 `jsfTaskExecutor` **并发**调用 `queryGiftCardRechargeInfoStrategy` + `queryMonthlyCardRechargeInfoStrategy`，超时 `THREAD_TIMEOUT=100ms`（行82, 599/607）；合并两路结果。空→"调用激励未查询到充值档位"
6. 三路匹配：`getMatchRechargeResult`（普通）、`getMatchRechargeResult`（月卡信用）、`getMatchMonthlyRechargeResult`（月卡即买即用）（行194-209）
7. `validateRechargeInfo`，验资后空→"未通过卡和红包验资接口校验"（行214-217）
8. 三路一致性校验，任一失败→`buildNotFinish`：
   - `checkRecommendRechargeInfo`（普通/月卡信用，行720-791）
   - `checkRecommendMonthlyRechargeInfo`（月卡，行318-347）
9. size==1 且 `monthlyBrandMealCardMixRecommend` → 回填 rechargeInfoList；subMsg="提单前校验通过"（行237-242）

**普通/信用档位校验规则**（checkRecommendRechargeInfo 行720-791）：targets 空→通过；结果空或数量不一致→"档位数量不一致"；按 activityId 分组，缺失→"档位活动id不一致"，重复→"返回重复活动"，档位非唯一→"档位数量不唯一"；逐项比 memberId/activityId/rechargeAmount/totalGiftAmount→不符 "档位信息不匹配"；赠金需 `HONGBAO_BONUS_TYPE_LIST.contains(type) && stepId 匹配` 至少一条→否则 "赠金信息不匹配"

**月卡档位校验规则**（行318-409）：targets 空→通过；匹配结果空→"无匹配结果"；出现重复 rechargePriceId→"返回重复 rechargePriceId"；入参档位数 ≠ 匹配档位数→"档位数量不一致"；逐条校验核心字段（type/subType 非空、rechargeAmount>0、rechargeLimit>0、validityPeriodDays>0）→"入参核心字段不合法"；入参重复 priceId→"入参重复"；核心字段匹配（type/rechargePriceId/rechargeAmount/rechargeLimit/validityPeriodDays 全等）→否则 "核心字段不匹配"

**月卡档位匹配维度**（matchMonthlyRechargePrice 行461-473）：`rechargeAmount`(金额) + `rechargeLimit`(次数/券包数) + `validityPeriodDays`(有效期天数) 三者全等。活动类型匹配仅比 `type`（matchMonthlyActivityType 行453-455）。

**月卡查档位 subType 绑定**（buildRechargeInfoQueryParam 行688-693）：月卡即买即用查询构造的 `RechargeInfoQueryParam` 固定 `type=PropertyTypeEnum.MONTHLY_CARD(4)`、`subType=SubPropertyTypeEnum.MEAL_BRAND_CARD.subTypeId(1089)`——印证月卡挂在品牌饭卡(1089)下。

##### 3.5 doMonthlyCardRecommend（月卡代我充推荐核心算法）

[core:代码分析 CommonRechargeInfoServiceImpl.java doMonthlyCardRecommend 快照d64d594a 行2934-3066；commit 9b0313b72/43fe472bd]

**V26 月卡代我充选档（2026-12 新增）**：静态版本表新增 `26→getTargetPriceInfoV26`，与既有 V10/V13 并存，不能将 V13 的“不可覆盖取最大档”套到 V26。活动须 `supportMonthlyCard=true`；候选档须支持代我充、赠金>0、过实名门槛且本赠金覆盖计算金额，候选集为空返回空。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:166-167,1237-1389，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

- 排序范围是全部档位中有赠金且支持代我充的档，不等于候选集；按 `gift/(recharge+gift)`、scale=4、HALF_EVEN 算比例，compareTo 去重升序取第二小，仅一个比例取唯一值，同比例取本金最小档。
- 第二小不在候选集时直接回退候选集最小本金档并跳过守门；第二小在候选集时，本金 >= `guardRechargeAmountThreshold` 或比例 > `guardGiftRatioThreshold` 任一命中即回退候选集最小本金档，不二次守门。本金阈值 null/<=0 默认 1000；比例阈值 null/<=0/>1 默认 0.20，合法区间 (0,1]。静态代码不证明 V26 或这些场景配置已在 DUCC 开启。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:43-49,1364-1380,1404-1457,1471-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

被 §3.1/§3.3 严选与混合策略调用，决定"哪些月卡代我充卡走已有余额抵扣、哪些需即买即用补次数"。入参 `(model, rechargeInfoVos, finalPriceCalConfig)`：
1. `monthlyCanUseMids` 空→直接返回。
2. 建 mid→月卡代我充档位映射：只取 `supportMonthlyCard=true` 的卡，**仅保留最优档位=第一个**(`rechargePriceInfos.get(0)`)。
3. 逐 mid 处理，仅"待支付金额>0"才纳入；余额≥待抵扣时——**必须本金余额(bjBalance)>0 且赠金余额(zjBalance)>0（本金和赠金都有可用余额）才把该 mid 计入可扣减月卡**（20260611 新增，与用卡逻辑一致）；否则需额外即买即用档位（本金+赠金后能覆盖，或 `deductValidateType==TAG_ONE`）。
4. 月卡次数判定（**2026-11 背包式新口径**，取代"mid 张数前N切分"老口径）：先由计次引擎（§3.7）算出计次总单元数 `totalCount` 与逐 mid 单元数 `usageByMid`；`availableMonthlyCardBalance >= totalCount` →全部走月卡余额(`monthlyBalanceCanUseMids`)；不够时按"赠金抵扣金额降序"排序逐 mid **背包式分配**：每个 mid 的需求 = 该 mid 的单元数（`usageByMid.getOrDefault(mid,1)`，VENDER 老口径下每 mid=1、与按张数等价）；**动态门槛**——余额+充值池剩余合起来仍不够的 mid 整卡跳过（后续更小的 mid 仍可装入）；**整卡互斥**——能被剩余余额装下的进余额集，否则进即买即用集(`monthlyRechargeAndUseAmountCanUseMids`)；剩余次数**严格顺序消耗**：先扣光余额再扣充值池。灰度判定与计次结果挂载在本方法内一处完成（行3012-3015）。2026-11 前老口径为"按可用 mid 张数判定 + 前 availableCount 个切分"。[core:代码分析 CommonRechargeInfoServiceImpl.java 行3021, 3030-3069 快照d64d594a；旧实现 43de5317c 行2931-2962 已被推翻]
5. 赠金抵扣排序：有 `finalPriceCalConfig` 走 `virtualCardFinalPriceApi.calVirtualCardDiscount`；否则本地 `calMidCalSubAssetDiscountAmountForSort`（按本赠金等比例：赠金抵扣=实际抵扣×赠金/(本金+赠金)）。
6. 结算特殊：`filterMonthlyRechargeWithCheckRelatedBalance=true` 且有互斥饭卡有余额→`blockMonthlyRechargeRecommend`（不推月卡即买即用）。

> 双余额门禁(20260611)是"推荐月卡增加校验项"这批提交的核心业务规则，PRD 谈月卡代我充抵扣条件必须体现"本金、赠金都需有余额"。余额直用全量分支的双余额门禁（本金>0 且赠金>0，行2986-2988）未变。[core:代码分析 CommonRechargeInfoServiceImpl.java 行2983-2987 快照d64d594a]

##### 3.6 近期"推荐月卡增加校验项"加固点（风控参数 + 费项开关）

2026-06 下旬一批 `feat: 推荐月卡增加校验项` 提交，在推荐/风控旁支加固月卡链路：

[core:代码分析 RechargeRiskHelper.java buildPromotionRiskParam 快照43de5317c commit 88a18a10b/dc86c8c3c]
- **风控参数兜底**：`userIp` 缺省时用 `IPUtil.getLocalIp()` 兜底（原直接取 paramDTO.ip，可能为 null）；`buildPromotionRiskParam` 新增 `RiskInfoVo` 入参，`riskInfoVo.eid` 覆盖 `queryParam.eid`（月卡风控 eid 传递修正）。同批 `QueryGiftCardRechargeInfoByVendorStrategy` checkParam 加 businessEnvVO 非空校验、非逃生风控场景时 eid 必填。

[core:代码分析 RechargeBizSceneConfig.ignoreFee / ExpKeyConstants.IGNORE_FEE 快照43de5317c commit 68c71c6e7]
- **忽略费项开关**：场景配置 `ignoreFee=true` 时，给查卡参数 `remarkMap` 打 `IGNORE_FEE=1`（下游不返回费项配置）。

##### 3.7 月卡使用次数计次引擎（2026-11 新增，STORE_WAVE_ADDR 新口径）

**月卡次数怎么算的现状答案**：按 mid×门店×配送波次×地址 组合单元计次（STORE_WAVE_ADDR 模式）；灰度未命中/维度缺失/异常时回退 VENDER 老口径（每 mid 计 1 次）。

###### 3.7.1 计次入口与灰度双锁

[core:代码分析 MonthlyCardUsageCalculator.java:60-210；MonthlyUsageStoreWaveAddrCalcConfig.java:22-25；MetaData.java:539-549(@LafValue DUCC 注册)；RechargeHelper.java:962-967；commit 344e57548/8f0f834f3/3104b28d1；2026-11 代码同步]

新增唯一计次入口 `MonthlyCardUsageCalculator`，灰度**双锁**：
- **锁1（DUCC 场景标或 bizTags 命中）**：DUCC 配置 `monthlyUsageStoreWaveAddrCalcConfig` 的 `globalEnable=true` 直接启用；否则要求 `BusinessEnvVO.bizTags` 与配置 `bizTagSet` 交集命中才启用（约定值 **"WEEKLY"**，即月卡周菜单场景标）。
- **锁2（维度完整性 strict 校验）**：命中卡的全部商品 `storeId`/`deliveryWave` 非 blank、`deliveryAddress` 非 null 且四级 id（provinceId/cityId/countyId/townId）全非 null（townId=0 合法，不校验>0）、`addressDetail` 非 blank；任一缺失**整单回退**老口径。

**回退口径（VENDER）**：每 mid 记 1 次，totalCount=mid 数。未命中灰度 / 维度缺失 / 任何 Throwable 异常均回退 VENDER，异常不抛主链。纯内存计算，无 DB/RPC 依赖。

计次单元：命中时按 mid×门店×波次×地址 组合计数，unitKey=`{memberId}_{storeId}_{deliveryWave}_{addrKey}`；addrKey 优先取 `AddressInfoVo.id`（新增的地址唯一id），为空时取 MD5(省|市|区|镇|详细地址) 前16位十六进制。

灰度判定在推荐链 `doMonthlyCardRecommend` 一处集中做（CommonRechargeInfoServiceImpl.java:3012-3015），结果挂 `RechargeInfoRecommendModel.monthlyUsageResult` 供下游统一读取。

> 代码 javadoc（MonthlyUsedDetailKey、DiscountVo、Calculator）仍写 "grayTag=3 命中"，但实现已改为 bizTags 含 WEEKLY + DUCC 双锁（commit 344e57548 从 grayTag=3 改造、911195402 升级为配置对象），注释滞后于实现，**以实现为准**。

###### 3.7.2 试算侧（选卡）独立计次与明细下发

[core:代码分析 SelectGiftCardStrategy.java:618-619,631-646,706,856,876-910,1211；DiscountVo.java:157-183；MonthlyCardUsageResult.java:43-57；commit dfe9f3b70；2026-11 代码同步]

选卡策略（试算侧）对勾中的月卡代我充卡（月卡分组内 cardCheckType=true）按 `discountSkus` 的 skuUuid 反查订单商品构造命中关系（HitMonthlyCard），**独立跑一次计次引擎**（与推荐侧互不共享）。无命中商品的勾选卡不计入（原口径按勾选张数计）。

总优惠 `DiscountVo` 新增 `monthlyUsedDetailMap` 字段，仅 STORE_WAVE_ADDR 模式下发 4 个固定 key：
| key | 含义 |
|-----|------|
| monthlyUsedTotalCount | 本单总使用月卡次数 |
| monthlyUsedCountByMid | 按 mid 次数（JSON） |
| monthlyUsedCountByUnit | 按单元次数（JSON） |
| monthlyCalcDimensionMode | 实际计算模式标识 |

VENDER 模式返回 **null**（区分"没算"与"算了但为空"）。字段类型刻意为 `Map<String,String>` 而非嵌套泛型——JSF hessian 反序列化嵌套泛型会丢类型。

`DiscountVo.monthlyUsed`（月卡使用数汇总）与月卡即买即用判定里的 monthlyUsed 均从"勾中月卡张数"改为计次结果 totalCount。

###### 3.7.3 计次依赖的新入参维度（2026-11 新增）

[core:代码分析 ProductVO.java:189-192,458-467；AddressInfoVo.java:39-41,99-107；BusinessEnvVO.java:73-78；MonthlyUsedDetailKey.java:36；commit ab475b61e/e007673a5；2026-11 代码同步]

| 入参 | 位置 | 含义 |
|------|------|------|
| 商品 deliveryWave | ProductVO | 配送波次id，注释明确"月卡周菜单-传预计配送时间" |
| 地址 id | AddressInfoVo | 地址唯一id，计次 unitKey 的 addrKey 优先使用 |
| bizTags 约定值 "WEEKLY" | BusinessEnvVO | 月卡周菜单使用新计数算法标识（灰度锁1的命中值） |

SDK 内无任何代码给 deliveryWave 赋值（全库仅 ProductVO 的 getter/setter），由结算/试算**调用方传入**。四级行政区地址字段为既有字段，本次仅补 id。

###### 3.7.4 月卡档位默认全量勾选试算：功能标通道 defaultSelectMonthlyStepWhenCoverFee（2026-11 新增）

[core:代码分析 MonthlyCardHelper.java:32-79；CommonRechargeInfoServiceImpl.java:2433-2446；ExpKeyConstants.java:242-249；MonthlyCardHelperSelectStepTest.java；commit 7a2ffe9d5/60a1f4087；2026-11 代码同步]

月卡模拟勾选试算构造参数时，是否将全部月卡充值档位纳入勾选的判定（`MonthlyCardHelper.shouldDefaultSelectMonthlyStep`），从"仅 DUCC 场景配置 `defaultSelectMonthlyRechargePrice=true`"扩展为二者任一：
1. DUCC 场景开关 true；
2. **入参功能标 `defaultSelectMonthlyStepWhenCoverFee` 命中**（extMap key 存在且 value="true"）**且**前置已算出月卡即买即用可一单回本（`recommendMonthlyCardRechargeVo.giftAmountCanCoverRechargeFee=true`）。

功能标命中但回本结果为 null（未进入计算）或 false（不足以回本）均不触发全量勾选。入参显式指定月卡档位时仍以入参为准。DUCC 字段 `defaultSelectMonthlyRechargePrice` 旧快照已有，本次属对既有开关的能力扩展而非新开关。

###### 3.7.5 混合结算推卡待抵扣金额口径开关 midSuitPayAmountByAvailableSum（主归属他域，记影响面）

[core:代码分析 RecommendRechargeBizSceneConfig.java:68-76；RechargeHelper.java:1446-1552；2026-11 代码同步]

场景配置新增 DUCC 开关 `midSuitPayAmountByAvailableSum`（默认 false，兼容旧 JSON）：false=原反向扣减口径（payAmount+已勾卡抵扣−该卡不可用商品抵扣之和）；true=正向求和口径（该卡可用商品抵扣金额之和，与 payAmount/已勾卡无关；skuPrice/needDiscountAmount+费项；uuid 维度优先、skuId 维度兜底）。

**对月卡的唯一影响**：该金额即 `doMonthlyCardRecommend` 使用的 mid 维度待抵扣金额（月卡过滤"待支付金额>0"、余额覆盖比较、赠金抵扣比例计算的数据源，行2974/2981），开关打开后月卡推荐输入口径随之改变。**该开关属购物卡混合结算通用机制（主归属购物卡/混合结算），详见 recharge/recommendation 模块**，月卡只是消费方之一。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#3. 月卡推档位策略体系（4 个 Monthly* 策略类）` |

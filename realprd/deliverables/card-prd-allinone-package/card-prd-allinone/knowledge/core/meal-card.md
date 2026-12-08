# Core 知识：外卖卡/月卡域

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-07-10（代码快照 43de5317c，月卡展示字段扩充见 §4）
> 说明：本文件中的类名/接口名/字段名/行号仅供内部验证。PRD 产出遵循"全文业务语言"，不出现这些技术标识。

---

## 0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）

[core:代码分析 SubPropertyTypeEnum.java 行13-50]

`SubPropertyTypeEnum` 构造参数顺序：`(subTypeId, name, hongbaoOrg, hongbaoOrgFlag, bizType, cardType[, isGiftCard])`。其中 `cardType`：1=品类卡，2=品牌卡。

| 枚举 | subTypeId | 名称 | 红包体系(hongbaoOrg) | bizType | cardType | 行号 |
|------|-----------|------|---------------------|---------|----------|------|
| MEAL_CARD | 1084 | 外卖卡 | Takeout_Card | 10 | 1（品类卡） | 21-22 |
| MEAL_BRAND_CARD | 1089 | 外卖品牌卡 | Takeout_Brand_Card | 15 | 2（品牌卡） | 35-36 |
| EMPLOYEE_MEAL_CARD | 1090 | 员工饭卡 | null | 17 | 1 | 38 |
| B_MEAL_CARD | 1091 | 企业B饭卡 | null | 18 | 1 | 40 |
| GROUP_MEAL_CARD | GROUP_MEAL | 聚合卡-饭卡 | null | 0 | 1 | 47 |
| GROUP_MEAL_BRAND_CARD | GROUP_BRAND_MEAL | 聚合卡-饭卡 | null | 0 | 2 | 48 |

**关键事实：月卡不是独立 subTypeId。** 月卡在代码中被识别为"品牌饭卡(1089) + 子业务类型=月卡信用卡"的组合：

[core:代码分析 MonthlyCardHelper.java isMonthlyCard 行18-24]
- `isMonthlyCard(VirtualCardVO)` 判定条件：`memberBusinessType == MEAL_BRAND_CARD.bizType(="15")` **且** `memberSubBusinessType == Constants.MEMBER_SUB_TYPE_MONTHLY_CREDIT_CARD(=2)`。
- 即月卡 = 品牌饭卡业务域(15)下子类型为"月卡信用卡(2)"的资产。

[core:代码分析 Constants.java 行221-223]
- `MEMBER_SUB_TYPE_CREDIT_CARD = 1`（信用卡）
- `MEMBER_SUB_TYPE_MONTHLY_CREDIT_CARD = 2`（月卡信用卡）

[core:代码分析 PropertyTypeEnum.java 行3-28] 充值档位查询用的资产大类 `type`：
| type | 名称 |
|------|------|
| 1 | 京豆 |
| 2 | 红包 |
| 3 | 购物卡 |
| 4 | 月卡（MONTHLY_CARD） |
| 5 | E卡 |

> 月卡档位查询时 `type=4(MONTHLY_CARD)`，而落到具体卡时 `subType` 取 1089（品牌饭卡）。见 §4 MonthlyCardRechargeInfoCheckStrategy.buildRechargeInfoQueryParam。

---

## 1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）

[core:代码分析 IMealCardSoaService.java 行18-33 / MealCardServiceRpcImpl.java 行37-114]

`MealCardServiceRpcImpl implements IMealCardSoaService`，常量 `SYSTEM_NAME = "virtual-card-sdk"`，底层依赖外部 SOA `MealCardBizJsfService`（饭卡/月卡系统）。仅 2 个方法：

### 1.1 batchQueryCreditRechargeFee — 批量查询信用充值费用

[core:代码分析 MealCardServiceRpcImpl.java batchQueryCreditRechargeFee 行51-85]

- 入参：`List<CreditRechargeFeeQueryDTO>` + `IUserInfoDTO`
- 出参：`ResultDTO<List<CreditRechargeFeeRespDTO>>`
- 下游：`MealCardBizJsfService.batchQueryCreditRechargeFee(CreditRechargeFeeReq)`
- 逻辑：
  1. 构造 `CreditRechargeFeeReq`，`systemName="virtual-card-sdk"`，转换查询条件列表（行56-57）
  2. 当 `userInfoDTO` 非空时，构造 `CreditRechargeDefaultSelectVO`：userPin、scoreMemberLevel、tags、flagInfo，`needDefaultSelectCreditRechargeFlag` 取自 `userInfoDTO.extendMap` 的 `NEED_DEFAULT_SELECT_CREDIT_RECHARGE_FLAG`（缺省 false）（行58-65）→ 用于让下游返回默认勾选的信用充档位
  3. 下游返回 `!checkFail()` 且 data 非空 → 转换为 `CreditRechargeFeeRespDTO` 列表（行74-77）
  4. 异常：catch `Throwable` → 返回 `ErrorCodeEnum.SYSTEM_RPC`（行80-83）

入参字段 [core:代码分析 CreditRechargeFeeQueryDTO.java 行18-24]：`id`、`rechargeAmount`、`giftAmount`、`vendorId`、`venderAttribute`

出参字段 [core:代码分析 CreditRechargeFeeRespDTO.java 行13-22]：`id`、`rechargeAmount`、`giftAmount`、`discount`、`supportCreditRecharge`(是否支持信用充)、`fee`(费用)、`extMap`、`defaultSelectCreditRecharge`(是否默认勾选信用充)

### 1.2 queryMonthlyCardRules — 查询月卡规则

[core:代码分析 MealCardServiceRpcImpl.java queryMonthlyCardRules 行88-113]

- 入参：`MonthlyCardRulesReqDTO`
- 出参：`ResultDTO<MonthlyCardRulesRespDTO>`
- 下游：`MealCardBizJsfService.queryMonthlyCardRules(MonthlyCardRulesReq)`
- 逻辑：
  1. 转换请求，`systemName="virtual-card-sdk"`，**`queryType=1`（固定，只查月卡规则明细信息）**，透传 `extMap`（行91-95）
  2. 下游返回 `!checkFail()` → 转换为 `MonthlyCardRulesRespDTO`（行103-105）
  3. 异常：catch `Throwable` → `ErrorCodeEnum.SYSTEM_RPC`（行108-111）

入参字段 [core:代码分析 MonthlyCardRulesReqDTO.java 行13-26]：`pin`、`flagInfo`、`scoreMemberLevel`、`provinceId`/`cityId`/`countyId`/`townId`（四级地址）、`subType`、`extMap`、`tags`、`userLevel`、`functionShieldLabel`(功能屏蔽标，如屏蔽券查询)

出参结构 [core:代码分析 MonthlyCardRulesRespDTO.java 行15-19]：`showMonthlyCard`(是否展示月卡)、`extMap`、`monthlyCardRulesVoList`(List)

单条规则 [core:代码分析 MonthlyCardRulesDTO.java 行12-24]：`uuid`(规则唯一id)、`monthlyCardSkuId`、`monthlyCardPrice`(月卡价格)、`monthlyCardOriginalPrice`(原价)、`estimatedSaveAmount`(预计省)、`couponMaxDiscount`(券最大优惠)、`couponNum`(券包数量)、`validityPeriodDays`(有效期天数)、`monthlyCardImg`(月卡图)、`couponVOList`(券列表)

月卡券 [core:代码分析 MonthlyCardCouponDTO.java 行18-35]：`name`、`value`、`otherL`、`batchId`、`num`、`couponStyle`(3=折扣券/0=满减券/54=类满减券)、`benefitTip`、`batchIdList`、`extMap`

> 外卖卡 RPC 层只提供"信用充费用查询"和"月卡规则查询"两类只读能力；普通充值/送礼/周期/转赠的下单履约不在该 RPC，而是通过充值活动类型(§2)走礼品卡下单与激励档位查询链路。

**JSF Consumer 配置** [core:代码分析 spring-config-jsf.xml 行764 mealCardBizJsfService]：alias=`${meal.card.jsf.alias}`(jsf_alias.properties: meal_card_dev)、**timeout=1000ms、retries=0(不重试)、serialization=hessian**。即上面两个只读 RPC 的下游调用超时 1 秒、失败不重试。

---

## 2. 充值活动类型枚举映射（RechargeActivityTypeEnum）

[core:代码分析 RechargeActivityTypeEnum.java 行16-339]

构造参数顺序（行429-446）：`(code, positionCode[激励position], actCode[激励actType], cardTypeCode[激励卡类型 1=品类卡], orderTypeCode[礼品卡下单RechargeType], orderChannel[礼品卡下单Channel], orderBusiness[礼品卡下单Business], des, supportedOperateTypes, cardType[=subTypeId], riskSceneType[礼品卡风控场景], businessType[礼品卡品类组])`

### 2.1 外卖卡（1084）充值活动

| 枚举 | code | orderType | channel | business | 描述 | 支持操作(supportedOperateTypes) | 行号 |
|------|------|-----------|---------|----------|------|-------------------------------|------|
| MEAL_CARD_NORMAL_RECHARGE | mealCardNormalRecharge | 101 | MEALCARD | 10 | 外卖卡普通充值 | PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG | 57-63 |
| MEAL_CARD_PRESENT_RECHARGE | mealCardPresentRecharge | 102 | MEALCARD | 10 | 外卖卡-送礼 | 同上 | 66-72 |
| AUTO_MEAL_CARD_NORMAL_RECHARGE | autoMealCardNormalRecharge | 103 | MEALCARD | 10 | 周期-外卖卡普通充值 | 同上 | 75-81 |
| AUTO_MEAL_CARD_PRESENT_RECHARGE | autoMealCardPresentRecharge | 104 | MEALCARD | 10 | 周期-外卖卡-送礼 | 同上 | 84-90 |
| MEAL_CARD_TRANSFER_PRESENT_RECHARGE | mealCardTransferPresentRecharge | 109 | MEALCARD | 10 | 外卖卡-转赠 | CHECK_AND_CONSUME_HONGBAO, CORRECT_HONGBAO, ORDER, ROLLBACK_GIFTCARD | 172-177 |
| MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL | mealCardTransferPresentRechargeFulfill | 110 | MEALCARD | 10 | 外卖卡-转赠-履约 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 206-212 |
| MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN | mealCardTransferPresentRechargeReturn | 110 | MEALCARD | 10 | 外卖卡-转赠-退回 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 215-221 |

外卖卡(1084)统一：positionCode=8、actCode=18、cardTypeCode=1（品类卡）、riskSceneType=3、businessType=10。

### 2.2 外卖品牌卡（1089）充值活动

| 枚举 | code | orderType | channel | business | 描述 | 支持操作 | 行号 |
|------|------|-----------|---------|----------|------|---------|------|
| MEAL_BRAND_CARD_NORMAL_RECHARGE | mealBrandCardNormalRecharge | 101 | MEAL_BRAND_CARD | 15 | 外卖品牌卡普通充值 | PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG | 117-124 |
| MEAL_BRAND_CARD_PRESENT_RECHARGE | mealBrandCardPresentRecharge | 102 | MEAL_BRAND_CARD | 15 | 外卖品牌卡送礼充值 | 同上 | 126-134 |
| MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE | mealBrandCardTransferPresentRecharge | 109 | MEAL_BRAND_CARD | 15 | 外卖品牌卡-转赠 | CHECK_AND_CONSUME_HONGBAO, CORRECT_HONGBAO, ORDER, ROLLBACK_GIFTCARD | 223-231 |
| MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL | mealBrandCardTransferPresentRechargeFulfill | 110 | MEAL_BRAND_CARD | 15 | 外卖品牌卡-转赠-履约 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 232-238 |
| MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN | mealBrandCardTransferPresentRechargeReturn | 110 | MEAL_BRAND_CARD | 15 | 外卖品牌卡-转赠-退回 | APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK | 240-246 |
| **MEAL_BRAND_CARD_CREDIT_RECHARGE** | mealBrandCardCreditRecharge | **111** | MEAL_BRAND_CARD | 15 | **外卖品牌卡信用充** | PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG | 265-273 |

外卖品牌卡(1089)统一：positionCode=8、actCode=18、cardTypeCode=2（品牌卡）、riskSceneType=8、businessType=15。

### 2.3 月卡充值活动

[core:代码分析 RechargeActivityTypeEnum.java MONTHLY_CARD_RECHARGE 行310-314]

| 枚举 | code | position | act | cardTypeCode | orderType | channel | business | 描述 | 支持操作 |
|------|------|----------|-----|--------------|-----------|---------|----------|------|---------|
| MONTHLY_CARD_RECHARGE | monthlyCardRecharge | -1 | -1 | 1 | 102 | "" | PurchaseBusinessEnum.MONTHLY_CARD.getType() | 月卡权益包充值下单 | ORDER, GET_URL |

> position/act=-1，表示月卡不走"激励position/actType"档位查询通道，而是走 §4 的 MealCard SOA 月卡规则查询通道。月卡下单仅支持 ORDER、GET_URL 两个操作（无预占/红包核销）。

### 2.4 操作类型枚举（RechargeOperateTypeEnm）

[core:代码分析 RechargeOperateTypeEnm.java]

| code | 含义 | 阶段 |
|------|------|------|
| freeze | 冻结 | 充值单前 |
| preAllocate | 预占 | 充值单前 |
| checkAndConsumeHongBao | 校验并核销红包 | 充值单前 |
| cancelPreAllocate | 取消预占 | 充值单前 |
| correctHongBao | 冲正红包 | 充值单前 |
| sendUpdateMsg | 通知激励下单成功 | 下单 |
| order | 下单 | 下单 |
| rollbackGiftCard | 本金回滚 | 回滚 |
| getUrl | 获取充值链接 | 下单 |
| unfreeze | 解冻 | 回滚 |
| applyChargeGiftCard | 申请充值下单 | 履约 |
| transferHongBao | 红包转移 | 履约 |
| sendAwardBack | 回调礼品卡赠金发放信息 | 履约 |
| sendCompleteMsg | 发送履约完成mq | 履约 |

**操作集合差异（按充值味型）**：
- 普通充/送礼/信用充/周期充：预占型 5 操作（preAllocate, cancelPreAllocate, order, getUrl, sendUpdateMsg）
- 转赠（主单）：红包核销型 4 操作（checkAndConsumeHongBao, correctHongBao, order, rollbackGiftCard）—— 用核销/冲正红包替代预占/取消预占
- 转赠-履约/退回：履约型 4 操作（applyChargeGiftCard, transferHongBao, sendCompleteMsg, sendAwardBack）

### 2.5 静态分类集合

[core:代码分析 RechargeActivityTypeEnum.java 行422-427]
- `RECHARGE_FULFILL_ACTIVITY_SET`（转赠履约/退回集合）= { MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL, MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN, MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN, MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL }
- `BALANCE_TRANSFER_TYPE_SET`（余额转赠集合）= { MEAL_CARD_TRANSFER_PRESENT_RECHARGE, ...FULFILL, ...RETURN, MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE, ...FULFILL, ...RETURN }（6 项，外卖卡+品牌卡的转赠/履约/退回全集）

> 转赠链路是"主单→履约→退回"三段式：转赠下单(109)产生主单，履约(110 fulfill)完成实际充值，超时未收/失败走退回(110 return)。

### 2.6 周期充值（autoMealCard）机制（代码可见事实）

[core:代码分析 RechargeActivityTypeEnum.java 行75-90]
- 周期充值在本 SDK 中仅体现为两个独立活动类型：AUTO_MEAL_CARD_NORMAL_RECHARGE（orderType=103）、AUTO_MEAL_CARD_PRESENT_RECHARGE（orderType=104）。
- 这两类与对应的普通充(101)/送礼(102)在 position/act/cardType/支持操作上完全一致，**唯一区别是 orderTypeCode（103/104）**——即下单时透传给礼品卡的 RechargeType 不同，由下游按周期单处理。
- 本 SDK 代码内未见周期调度/扣费定时逻辑，周期触发归下游（礼品卡/订单系统），SDK 只负责活动类型映射与下单透传。

[core:代码分析 AutoRechargeInfoVo.java / TransactionTypeEnum.java 快照43de5317c]
- **周期参数结构** `AutoRechargeInfoVo`：`cycleTime`(周期时间)、`cycleType`(周期类型：**1=日 2=周 3=月 4=季 5=年**)、`whatTime`(周期内第几次)。
- **周期交易类型** `TransactionTypeEnum`：正向 103(周期普通充)/104(周期送礼充)/106(周期收礼)；逆向 203/204/206（`giftCardMealAuto*Rf`）。资金类型均 `PRINCINPAL_SHOPPING_CARD_TYPE`。`ExportTransactionTypeEnum` 对外同。即现有库 §2.6 只记 orderType 103/104 的差异，周期参数枚举与周期收礼/逆向交易类型在此补齐。

---

## 3. 月卡推档位策略体系（4 个 Monthly* 策略类）

四个策略均继承 `AbstractCommonStrategy<Result<RecommendRechargeInfoResult>, RecommendRechargeInfoParam>`，注入 `RechargeInfoService`，降级开关统一为 `!metaData.isRecommendShoppingCardRechargeInfoSwitch()`。职责区别如下：

| 策略类 | 业务定位 | 入参强校验差异 | 是否查红包试算 | 是否模拟勾选试算 | 创建日期 |
|--------|---------|----------------|----------------|------------------|---------|
| MonthlyCardRechargeInfoQueryAndRecommendStrategy | 查询+推荐（返回卡列表+档位+月卡推荐） | 不强校验 riskInfo/orderExt；**无入参屏蔽规则(checkBlockRule)** | 是（批量试算红包） | 否 | 2026/1/27 |
| MonthlyCardRechargeInfoStrictSelectStrategy | 严选（结算严格选卡试算） | 强校验 riskInfo+orderExt；屏蔽规则命中→`needRecommendRecharge=false` 但流程继续 | 是 | 是（selectVirtualCardMix） | 2026/1/29 |
| MonthlyShoppingCardRechargeInfoStrategy | 月卡+品牌饭卡混合即买即用推荐+试算 | 强校验 riskInfo+orderExt | 否（跳过风控，礼品卡check内部含风控） | 是（月卡即买即用试算一单回本） | 2026/2/3 |
| MonthlyCardRechargeInfoCheckStrategy | 提单前校验（档位/赠金一致性校验） | 强校验 rechargeStepInfoVos+selectVirtualCards | 否 | 否 | 2026/2/4 |

### 3.1 MonthlyShoppingCardRechargeInfoStrategy（月卡购物卡混合推荐）

[core:代码分析 MonthlyShoppingCardRechargeInfoStrategy.java doBusiness 行65-224]

主流程（命中任一前置失败即返回空结果对象，subMsg 带原因）：
1. **场景配置（Step 0）**：`metaData.getRecommendRechargeBizSceneConfig(bizSceneCode, pin)`，配置或 `supportedRechargeActivityTypeSet` 为空 → "未获取到该场景配置"（行74-80）
2. **无待支付金额拦截**：`payAmount<=0` 且 `!allowPayAmountZero` → "无待支付金额，不推荐档位"（行82-85）
3. **入参屏蔽规则（Step 1）**：`RechargeHelper.checkBlockRule`（ducc QL 规则），命中 → 空（行88-93）
4. **卡类型→活动类型筛选（Step 2）**：`getMatchActivityTypeEnums`（按卡类型过滤支持的活动类型），空 → "未获取到该卡类型场景配置"；再 `filterBPinBlockActivityType`（按 B 端 pin 屏蔽），空 → "无匹配卡类型或所有卡类型均命中Bpin屏蔽逻辑"（行96-106）
5. **查卡 + 查月卡账户（Step 3，并发）**：`queryMonthlyCardAccountSync`（异步查月卡账户）+ `queryCardsForSku`（调 e 卡推荐卡接口查 SKU 可用卡，**多张取第一个**）。查卡空 → "调用礼品卡未查询到可推荐卡"（行108-126）；月卡账户结果 `!isFinish` → "调用账务系统获取月卡信息异常"（行130-135）
6. **指定 mid 筛选**：`decideCardRecommendAndRefreshModel`，`activityTypeMidMap` 空 → 返回 model.errorMsg（行139-142）
7. **是否可用月卡**：`checkCanUseMonthlyCard` → `setNeedMonthlyRecharge(true)`（行144-146）
8. **查档位（Step 3.2）**：`queryRechargeInfo`，空 → errorMsg="调用激励查询档位结果为空"；`doMatchAndFilterRechargeInfoResult`（入参指定活动过滤）、`doMatchAndFilterRechargePriceResult`（入参指定档位过滤），过滤后空 → 空结果（行149-162）
9. **档位计算（Step 4）**：`calculateRechargeInfoWithTarget`。当结果仅 1 条且 `monthlyBrandMealCardMixRecommend=true` → 用 `mixRecommendCalculateMethodVersionMap` 再算一次混合推荐；否则 `rechargeInfoVos` 置空（行166-174）。`doMonthlyCardRecommend` 处理月卡推荐（行176）
10. **验资（Step 5，并发）**：`validateRechargeInfo`（本金校验+赠金发放，有一个不过即空）。`buildMonthlyCardRecommendVo`。验资后档位与月卡 mid 映射均空 → "未通过卡和红包验资接口校验"（行180-187）
11. **模拟勾选试算（Step 6）**：仅当 `monthlyRechargeAndUseAmountCanUseMids` 与 `monthlyRechargeInfoVos` 都非空时，构造 `SelectMonthlyRechargeStepInfoVos` 调 `selectVirtualCardMix` 试算（一单回本），结果 null → "模拟试算失败"（行189-197）
12. **结果组装**：直接充档位返回时（`monthlyBrandMealCardMixRecommend && size==1 && (monthlyCanUseMids 空 || 已有月卡即买即用推荐)`）调 `getRechargeInfoVosWithoutCredit` **抹去 supportCreditRecharge / supportMonthlyCard 标识**（行202-207, 228-242）；`mergeSelectResultIntoRecommendRechargeVo`，set `monthlyCardRecommendVo`（行208-210）

查档位扩展参数 `getRechargeInfoQueryParamExt`（行297-318）：`QUERY_MULTI_RECHARGE_INFO=true`（激励新接口）、`RECHARGE_INFO_ESCAPE_RISK_CONTROL=true`（跳过风控，礼品卡 check 内部已含风控）、`RECHARGE_SOURCE=FOR_JSY`、当 `!FUNCTION_MARK_QUERY_CREDIT_MEAL_BRAND` 时 `JUST_QUERY_ACTIVITY_BINDING_MEAL_BRAND_RECHARGE_INFO=true`（**结算不传信用饭卡标时返回原始普通饭卡活动，不返回聚合结构**）、`RECHARGE_INFO_QUERY_OPEN_CARD_INFO=true`、`RECHARGE_INFO_QUERY_MONTHLY=true`

### 3.2 MonthlyCardRechargeInfoQueryAndRecommendStrategy（查询+推荐）

[core:代码分析 MonthlyCardRechargeInfoQueryAndRecommendStrategy.java doBusiness 行57-192]

与 3.1 的关键区别：
- **无 checkBlockRule（入参屏蔽规则）步骤**；checkParam 不强校验 riskInfoVo/orderExtVo（行50-55），用 `RechargeHelper.handleOrderExt(param)` 补 orderExt（行63）
- **查红包**：`getHongBaoBatchSelectResultSync`（并发批量试算红包，按 skuUUid 维度返回可用/不可用红包），`!isFinish` → "批量试算获取sku可用红包异常"（行138-148），`mergeHongBaoAbilityInfoIntoResult`
- **返回完整卡列表**：`setSkuSuitCardResultVo`、`mergeRechargeInfoToCardInfoExt`（活动 id 绑定到卡）、`setRechargeInfoList(calculateRechargeInfo)`（行151-153）
- **月卡信息返回**：`checkCanUseMonthlyCard` 时构造 `MonthlyCardRecommendVo`（含 monthlyCardAccount + recommendMonthlyCardRechargeVo，后者的 rechargeInfoVoList=monthlyRechargeInfoVos）（行155-164）
- **到手价配置**：实名未通过(`realNameNoPass`)→`needValidateRealNameAmount=true`；构造 `FinalPriceCalConfig`（feeAvailableInfoList、hongBaoSupportFeeTypeList=shoppingCardFeeType、bjBalanceLimitForCardType、forzenHongBaoEndTimeMap、hongbaoExtJson）写入 extMap 的 `FINAL_PRICE_SDK_CONFIG`（行166-180）
- 查档位扩展参数额外含 `BLOCK_MONTHLY_RECHARGE_COUPON_QUERY=true`（**不需要获取月卡活动的赠券信息**）；且仅当 riskInfoVo 或 eid 为空才设 `RECHARGE_INFO_ESCAPE_RISK_CONTROL=true`（行199-225）

### 3.3 MonthlyCardRechargeInfoStrictSelectStrategy（严选）

[core:代码分析 MonthlyCardRechargeInfoStrictSelectStrategy.java doBusiness 行60-211]

与 3.1 的关键区别：
- **屏蔽规则命中不直接返回空**：`checkBlockRule` 失败 → `recommendRechargeInfo=Boolean.FALSE`，但流程继续（仅不推荐档位）（行83-88）
- model 构建带 `needRecommendRecharge=recommendRechargeInfo`、`useSdkResultForMonthly=Boolean.TRUE`（行104-112）
- **红包可用性校验更严**：`!needNotCheckHongbaoAbility && hongBao 结果为空` → "红包可用性校验异常"（行158-160）
- `doMonthlyCardRecommend(model, recommendResult, finalPriceCalConfig)` 传入到手价配置；**不支持档位混合推荐**，强制 `rechargeInfoVos` 置空（行174-176）
- 仅当 `monthlyMidRechargeInfoMap` 非空才 `validateRechargeInfo`；验资后空 → "未通过卡和红包验资接口校验"（行179-185）
- 末尾 `selectVirtualCardMix` 模拟勾选（有余额或有档位需勾选才试算）（行191）

### 3.4 MonthlyCardRechargeInfoCheckStrategy（提单前校验）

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

### 3.5 doMonthlyCardRecommend（月卡代我充推荐核心算法）

[core:代码分析 CommonRechargeInfoServiceImpl.java doMonthlyCardRecommend 行2854-2907]

被 §3.1/§3.3 严选与混合策略调用，决定"哪些月卡代我充卡走已有余额抵扣、哪些需即买即用补次数"。入参 `(model, rechargeInfoVos, finalPriceCalConfig)`：
1. `monthlyCanUseMids` 空→直接返回。
2. 建 mid→月卡代我充档位映射：只取 `supportMonthlyCard=true` 的卡，**仅保留最优档位=第一个**(`rechargePriceInfos.get(0)`)。
3. 逐 mid 处理，仅"待支付金额>0"才纳入；余额≥待抵扣时——**必须本金余额(bjBalance)>0 且赠金余额(zjBalance)>0（本金和赠金都有可用余额）才把该 mid 计入可扣减月卡**（20260611 新增，与用卡逻辑一致）；否则需额外即买即用档位（本金+赠金后能覆盖，或 `deductValidateType==TAG_ONE`）。
4. 月卡次数判定：`availableMonthlyCardBalance >= 可用mid数`→全部走月卡余额(`monthlyBalanceCanUseMids`)；不够→按"赠金抵扣金额降序"排序，前 availableCount 个用月卡余额、之后 rechargeLimit 个走即买即用充值(`monthlyRechargeAndUseAmountCanUseMids`)。
5. 赠金抵扣排序：有 `finalPriceCalConfig` 走 `virtualCardFinalPriceApi.calVirtualCardDiscount`；否则本地 `calMidCalSubAssetDiscountAmountForSort`（按本赠金等比例：赠金抵扣=实际抵扣×赠金/(本金+赠金)）。
6. 结算特殊：`filterMonthlyRechargeWithCheckRelatedBalance=true` 且有互斥饭卡有余额→`blockMonthlyRechargeRecommend`（不推月卡即买即用）。

> 双余额门禁(20260611)是"推荐月卡增加校验项"这批提交的核心业务规则，PRD 谈月卡代我充抵扣条件必须体现"本金、赠金都需有余额"。

### 3.6 近期"推荐月卡增加校验项"加固点（风控参数 + 费项开关）

2026-06 下旬一批 `feat: 推荐月卡增加校验项` 提交，在推荐/风控旁支加固月卡链路：

[core:代码分析 RechargeRiskHelper.java buildPromotionRiskParam 快照43de5317c commit 88a18a10b/dc86c8c3c]
- **风控参数兜底**：`userIp` 缺省时用 `IPUtil.getLocalIp()` 兜底（原直接取 paramDTO.ip，可能为 null）；`buildPromotionRiskParam` 新增 `RiskInfoVo` 入参，`riskInfoVo.eid` 覆盖 `queryParam.eid`（月卡风控 eid 传递修正）。同批 `QueryGiftCardRechargeInfoByVendorStrategy` checkParam 加 businessEnvVO 非空校验、非逃生风控场景时 eid 必填。

[core:代码分析 RechargeBizSceneConfig.ignoreFee / ExpKeyConstants.IGNORE_FEE 快照43de5317c commit 68c71c6e7]
- **忽略费项开关**：场景配置 `ignoreFee=true` 时，给查卡参数 `remarkMap` 打 `IGNORE_FEE=1`（下游不返回费项配置）。

---

## 4. 月卡档位查询底层策略（QueryMonthlyCardRechargeInfoStrategy）

[core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java doBusiness 行55-81]

位于 `strategy/shopcard` 包，是月卡档位的**实际数据来源**（被 §3 各策略并发调用）。`getStrategyName()="queryMonthlyCardRechargeInfoStrategy"`（MethodConstants.API_METHOD_QUERY_RECHARGE_INFO_MONTHLY_CARD），降级开关 `!metaData.isQueryMonthlyCardRechargeInfoSwitch()`。

流程：
1. 过滤 `type==MONTHLY_CARD(4)` 的查询参数，空→空结果（行59-66）
2. `getMonthlyCardRulesReqDTO` 构造请求（行146-174）：pin、`subType=monthlyParams[0].subType`、用户信息(flagInfo/scoreMemberLevel/tags/userLevel)、四级地址(province/city/county/town)、`extMap=riskInfoVo.riskExtMap`；若 `BLOCK_MONTHLY_RECHARGE_COUPON_QUERY=true` → `functionShieldLabel` 加 `"act"`（**屏蔽券查询**）
3. 调 `mealCardSoaService.queryMonthlyCardRules`（即 §1.2 RPC）
4. 结果 null / `!isFinish` / data null / **`!isShowMonthlyCard`** / `monthlyCardRulesVoList` 空 → 返回空（行75-77）
5. `getRechargeInfoVo` 转换（行83-115）：`type=MONTHLY_CARD(4)`、`subType=reqDTO.subType`。逐条规则映射为 `RechargePriceInfo`：
   - `rechargePriceId=uuid`、`rechargeAmount=monthlyCardPrice`、`skuId=monthlyCardSkuId`、`originalPrice=monthlyCardOriginalPrice`、`rechargeLimit=couponNum`（券包数量）、`validityPeriodDays`
   - 券列表 `couponVOList` → `orderGiftInfos`（buildOrderGiftInfo 行117-144：type=BONUS_COUPON_GROUP(2,优惠券)、stepId=batchId、prizeType=2，extMap 含券 name/value/other/num/style/benefitTip/batchIdList/ext）
   - extMap：`ESTIMATED_SAVE_AMOUNT`(预计省)、`COUPON_MAX_DISCOUNT`(券最大优惠)、`MONTHLY_CARD_IMG`(月卡图)、`MONTHLY_CARD_TOP_NAME`(顶部名称)、`MONTHLY_CARD_MID_INFO_LIST`(中部信息列表，JSON)、`MONTHLY_CARD_BOTTOM_BENEFIT`(底部权益文案)、`MONTHLY_CARD_USER_IDENTITY`(用户身份)、`MONTHLY_USER_TAG`(月卡用户标签)、`MONTHLY_CARD_COUPON_RIGHTS_TYPE_SORT_VALUE`(权益类型排序值) [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java 行104-113 快照43de5317c新增]
   - 券级 extMap（buildOrderGiftInfo）新增：`MONTHLY_CARD_COUPON_RIGHTS_TYPE`(权益类型)、`MONTHLY_CARD_COUPON_RIGHTS_TYPE_SORT_VALUE`(权益类型排序值)、`MONTHLY_CARD_TOP_NAME`、`MONTHLY_CARD_MID_INFO_LIST`、`MONTHLY_CARD_BOTTOM_BENEFIT` [core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java 行146-157 快照43de5317c新增]

> 2026-07 新增：月卡规则(MonthlyCardRulesDTO)与券(MonthlyCardCouponDTO)扩充了一批**端上展示字段**——顶部名称、中部信息列表、底部权益、用户身份、月卡用户标签、权益类型及其排序值，均透传到 extMap 供端上渲染。属展示能力增强，无业务逻辑变更。[core:代码分析 MonthlyCardRulesDTO.java / MonthlyCardCouponDTO.java 快照43de5317c]

> 月卡档位本质是"券包"：rechargeLimit 实为券包数量(couponNum)，价格为 monthlyCardPrice，权益以优惠券(couponVOList)形式承载。`showMonthlyCard=false` 时整体不展示月卡。

---

## 5. MonthlyCardHelper 核心方法

[core:代码分析 MonthlyCardHelper.java 行13-44]

| 方法 | 逻辑 | 行号 |
|------|------|------|
| `isMonthlyCard(VirtualCardVO)` | 判定虚拟卡是否月卡：`memberBusinessType=="15"(品牌饭卡bizType)` 且 `memberSubBusinessType=="2"(月卡信用卡)`。卡为 null 返回 false | 18-24 |
| `computeExpireDate(Date startTime, Integer expireDays)` | 计算过期时间点：从 startTime 起 +expireDays 天，取当天结束(23:59:59)。例：start=2024-07-01 23:00:00，expireDays=30 → 2024-07-31 23:59:59 | 34-38 |

---

## 6. 月卡推荐结果出参结构

[core:代码分析 MonthlyCardRecommendVo.java 行9-89] — 推荐接口出参挂载的月卡推荐对象：

| 字段 | 含义 |
|------|------|
| monthlyCardAccount | 月卡账户信息（见下） |
| monthlyCardCanUseForCreditRechargeCardVoList | 本单可用的"月卡权益用于信用充值卡"列表（用余额抵扣部分） |
| recommendMonthlyCardRechargeVo | 本单推荐的月卡权益即买即用信息 |
| recommendMonthlyCardCanUseForCreditRechargeCardVoList | 推荐充值后可用的月卡信用充值卡列表 |
| unUsedMonthlyCardInfo | 未使用的月卡信息 |
| unUsedRecommendMonthlyCardInfo | 推荐的未使用月卡信息 |

[core:代码分析 MonthlyCardRechargeRecommendVo.java 快照43de5317c]（recommendMonthlyCardRechargeVo 展开）：`needMonthlyCardRecharge`(是否需即买即用充值)、`rechargeInfoVoList`(即买即用档位=monthlyRechargeInfoVos)、`rechargeAndUseMonthlyCardAmount`(即买即用次数)、`rechargeAndUseGiftAmount`(赠金总抵扣)、**`giftAmountCanCoverRechargeFee`（月卡即买即用后赠金总抵扣是否覆盖充值费="一单回本"标识，端上展示关键）**。

[core:代码分析 UnUsedMonthlyCardInfo.java 快照43de5317c]（unUsedMonthlyCardInfo 展开）：`unUsableMonthlyCardAmount`(未使用/不可用月卡张数)、`recentlyExpiredTime`(最近过期时间)。

[core:代码分析 MonthlyCardAccount.java 行9-62]
| 字段 | 含义 |
|------|------|
| accountNo | 月卡账户唯一标识 |
| availableMonthlyCardBalance | 月卡账户当前可用**次数** |
| monthlyCardDiscountAmount | 享受的优惠/折扣金额 |
| monthlyCardSubAccountList | 子账户列表 |

[core:代码分析 MonthlyCardSubAccount.java 行10-47]：`accountNo`、`availableBalance`(可用次数)、`expireDate`(过期日期)

[core:代码分析 MonthlyCardUseVo.java 行10-60]（月卡使用回传）：`useAmount`(使用张数)、`rechargeAmount`(充值张数)、`rechargeAndUseAmount`(充值并使用张数)、`extMap`

[core:代码分析 MonthlyCardCanUseForCreditRechargeCardVo.java 行11-114]（月卡可用于信用充的卡）：`creditRechargeCardVo`(信用充卡余额)、`relatedCardSuitBalanceVos`(关联卡余额)、`creditRechargeCardRechargeInfoVo`(信用充活动)、`canUseSkuUuidSet`(可用商品UUID集)、`monthlyCreditRechargeAmount`(本金)、`monthlyCreditRechargeGiftAmount`(赠金)、`expireDate`、`estimateDiscount`(预估优惠)

[core:代码分析 MonthlyCardRecommendCheckVo.java 行10-49]（提单校验入参）：`monthlyCardForCreditRechargeCardSelectVos`(剩余次数可抵扣部分)、`recommendMonthlyCardForCreditRechargeCardSelectInfos`(推荐充值后可抵扣部分)、`monthlyRechargeStepInfoVos`(月卡权益包即买即用)

[core:代码分析 MonthlyCardForCreditRechargeCardSelectVo.java 行13-50]：`selectedCardInfo`(选中的月卡代充卡)、`relatedCardInfoList`(关联卡)、`rechargeStepInfoVo`(余额不足时选中的充值档位)

[core:代码分析 MonthlyRechargeStepInfoVo.java 行10-130]（月卡即买即用档位，注释明确月卡场景语义）：`type`、`subType`、`rechargePriceId`(月卡场景:唯一id)、`rechargeAmount`(月卡场景:月卡权益包价格)、`skuId`、`rechargeLimit`(月卡场景:券包数量)、`validityPeriodDays`(有效期天数)、`originalPrice`、`extMap`

---

## 7. 月卡账户查询与"是否可用月卡"判定

[core:代码分析 CommonRechargeInfoServiceImpl.java queryMonthlyCardAccountSync 行447-452]
- `queryMonthlyCardAccountSync` 通过 `subJsfTaskExecutor` 异步调 `assetEntityServiceRpc.queryAssetEntity(AssetEntityParamDTO{pin})`——月卡账户/次数来自**资产账户系统 AssetEntityService**，仅以 pin 为入参。

[core:代码分析 RechargeHelper.java checkCanUseMonthlyCard 行306-312]
- `checkCanUseMonthlyCard`：`monthlyCanUseMids` 为空→false，否则 true。即"是否可用月卡"取决于是否存在可用于月卡代我充的卡（mid）。

[core:代码分析 RechargeHelper.java filterMonthlyCanUseMids 行1045-1068]
- `monthlyCanUseMids` 集合的生成口径（doAfterQueryAllCardInfo 内）：筛"卡是品牌饭卡(1089) 且 子会员类型=月卡代我充(2) 且 有 parentMid 且 mid 非空"的卡；若 `checkMonthlyUsabilityWithFilterRelatedBalance=true`，再排除"关联卡有余额"的 mid。

[core:代码分析 RechargeHelper.java getMatchActivityTypeEnums 行2077-2093]
- 卡类型→活动类型映射：先由 `supportedRechargeActivityTypeSet`（场景配置的活动 code 集）映射为枚举，再用 `cardTypeSet` 按 `activityTypeEnum.getCardType()`（=subTypeId）过滤。即活动类型须同时满足"场景支持"且"卡类型匹配"。

---

## 8. 充值推荐场景枚举（饭卡/月卡相关触点）

[core:代码分析 ExportRecommendRechargeBizSceneEnum.java 行19-50]

| code | 说明 | 卡域 |
|------|------|------|
| mealBrandRechargeInfoRecommendFromShop | 门详推荐品牌饭卡充值档位(并模拟试算) | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromCart | 购物车推荐品牌饭卡充值档位(并模拟试算) | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromCart2DSJ | 购物车未勾选状态推荐充值档位(并返回推卡结果)计算到手价 | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromPDP2DSJ | 商详推荐充值档位(并返回推卡结果)计算到手价 | 品牌饭卡 |
| mealBrandRechargeInfoRecommendFromDSJ | 到手价推荐充值档位(并返回推卡结果)计算到手价 | 品牌饭卡 |
| checkOutWithRechargeShoppingCardV3 | 结算即买即用(购物卡-品牌饭卡)V3 | 品牌饭卡 |
| mealBrandMonthlyRechargeInfoRecommendFromShop | 门详推荐超级月卡充值(并模拟试算) | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromCart | 购物车推荐超级月卡(并模拟试算) | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromCart2DSJ | 购物车未勾选状态推荐超级月卡(并返回推卡结果)计算到手价 | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromPDP2DSJ | 商详推荐超级月卡(并返回推卡结果)计算到手价 | 月卡 |
| mealBrandMonthlyRechargeInfoRecommendFromDSJ | 到手价推荐超级月卡(并返回推卡结果)计算到手价 | 月卡 |
| checkOutWithRechargeMonthlyBrandMealCard | 结算即买即用(超级月卡代我充，单门店返回直接充) | 月卡 |

> 场景值 `bizSceneCode` 决定加载哪套 `RecommendRechargeBizSceneConfig`（ducc），从而决定支持的活动类型集、是否混合推荐(monthlyBrandMealCardMixRecommend)、是否允许零待支付(allowPayAmountZero)等开关。

**场景→策略类路由机制** [core:代码分析 RecommendRechargeInfoService.getRecommendInfoStrategy 行105-115]：入口按 `bizSceneCode` 从 DUCC `RecommendRechargeBizSceneStrategyConfig` 取该场景配置的策略 bean 名；`justCheck = (rechargeStepInfoVos 非空 || monthlyCardRecommendCheckVo 非空 || mode==RECOMMEND_MODE_SUBMIT_CHECK)` → justCheck 时用配置的 `checkStrategyName`，否则用 `recommendStrategyName`；再 `ApplicationContextUtils.getBean(strategyName)` 反射取策略实例。即 §3 的 4 个 Monthly 策略由"bizSceneCode + 是否提单校验"共同路由，非硬编码分发。

---

## 9. RPC 依赖与上下游系统

[core:代码分析 + dev-docs/08-外部系统依赖.md / 03-核心业务流程.md]

| 上游/下游系统 | 接口/方法 | 用途 | 溯源 |
|--------------|----------|------|------|
| 饭卡/月卡系统 MealCardBizJsfService | batchQueryCreditRechargeFee | 品牌饭卡批量查询信用充值费用 | MealCardServiceRpcImpl.java 行68 |
| 饭卡/月卡系统 MealCardBizJsfService | queryMonthlyCardRules | 查询月卡规则(queryType=1,只查明细) | MealCardServiceRpcImpl.java 行97 |
| 资产账户系统 AssetEntityService | queryAssetEntity | 查询月卡账户/可用次数(入参仅pin) | CommonRechargeInfoServiceImpl.java 行451 |
| 激励中台(礼品卡档位) queryGiftCardRechargeInfoStrategy | doBusiness | 查询普通/信用充档位 | MonthlyCardRechargeInfoCheckStrategy.java 行592 |
| 月卡档位 queryMonthlyCardRechargeInfoStrategy | doBusiness | 查询月卡券包档位 | MonthlyCardRechargeInfoCheckStrategy.java 行594 |
| 礼品卡 | queryCardsForSku | 按SKU查可用卡(多张取第一) | 各 Monthly 策略 Step 3 |
| 礼品卡 giftCardQueryServiceRpc | validateGiftCard | 月卡代充本金校验 | CommonRechargeInfoServiceImpl.java 行573 |
| 红包系统 hongBaoSendServiceRpc | validateHbRule | 红包验资 | CommonRechargeInfoServiceImpl.java 行556 |
| 红包系统 | getHongBaoBatchSelectResult | 批量试算 sku 可用/不可用红包 | QueryAndRecommend/StrictSelect 策略 |

调用特征：月卡账户查询、查卡、查档位（礼品卡+月卡+E卡三路）、批量试算红包等均通过 `subJsfTaskExecutor` **并发**执行，单路获取超时 `THREAD_TIMEOUT=1000ms`（CommonRechargeInfoServiceImpl 通用并发常量）；**唯独**提单校验策略 MonthlyCardRechargeInfoCheckStrategy 并行查两档位策略时用其类内私有 `THREAD_TIMEOUT=100ms`（见 §3.4）——两者是不同类的同名常量，不可混用。

---

## 10. 关键事实速查（PRD 撰写防错点）

1. **月卡 ≠ 独立卡种**：代码层月卡 = 品牌饭卡(1089) + 子业务类型 monthlyCreditCard(2)；档位查询 `type=4` 但落卡 `subType=1089`。[core:代码分析 MonthlyCardHelper.java 行22-23 / MonthlyCardRechargeInfoCheckStrategy.java 行690-691]
2. **外卖卡(1084)与品牌饭卡(1089)是两套卡类型**：cardType 分别为 1(品类卡)/2(品牌卡)，红包体系、风控场景(3/8)、business(10/15)均不同。涉及推荐域须先确认是哪类。[core:代码分析 SubPropertyTypeEnum.java 行21-36]
3. **信用充仅品牌饭卡有**：MEAL_BRAND_CARD_CREDIT_RECHARGE(orderType=111)只存在于 1089；外卖卡(1084)无信用充活动类型。[core:代码分析 RechargeActivityTypeEnum.java 行265-273]
4. **周期充与普通/送礼仅 orderType 不同**：autoMealCard(103/104) 与 mealCard(101/102) 其余映射一致，周期调度归下游。[core:代码分析 RechargeActivityTypeEnum.java 行75-90]
5. **转赠是三段式**：转赠主单(109)→履约(110 fulfill)→退回(110 return)，操作集合各不相同（核销红包型 vs 履约型）。[core:代码分析 RechargeActivityTypeEnum.java 行172-246]
6. **月卡档位本质是券包**：rechargeLimit=券包数量(couponNum)，权益以优惠券承载，showMonthlyCard=false 整体不展示。[core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java 行88-110]
7. **四个 Monthly 策略定位不同**：查询+推荐 / 严选 / 混合即买即用 / 提单校验，校验严格度与试算行为各异（见 §3 对比表）。
8. **校验类与推荐类失败语义不同**：CheckStrategy 失败 `buildNotFinish(FAIL)` 阻断提单；推荐类失败 `buildFinish(SUCCESS)+空结果` 不阻断。[core:代码分析 MonthlyCardRechargeInfoCheckStrategy.java vs MonthlyShoppingCardRechargeInfoStrategy.java]
9. **月卡账户来自资产账户系统**（AssetEntityService.queryAssetEntity，仅 pin 入参），不是饭卡 SOA。月卡规则/档位来自饭卡 SOA(queryMonthlyCardRules)。两个下游须分清。[core:代码分析 CommonRechargeInfoServiceImpl.java 行451 / QueryMonthlyCardRechargeInfoStrategy.java 行72]

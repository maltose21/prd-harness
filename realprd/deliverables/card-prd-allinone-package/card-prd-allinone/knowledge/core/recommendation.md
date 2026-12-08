# Core 知识：推荐域

> 来源：virtual-card-sdk 代码分析 + 研发文档。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-07-10（代码快照 43de5317c，重蒸馏 diff 合并：修正 E卡/购物卡主链路分流机制描述 + 补选卡力度比 scale 精度/风控 data==null 保守放行/场景码枚举/positionCode 变体/信用充默认勾选/calculatedAmount 构造顺序）

## 推档位接口入口

- **JSF接口**：`VirtualCardQueryService.recommendRechargeInfo`
- **内部路由**：`RecommendRechargeInfoService.execute()` → 通过 DUCC 配置的 `RecommendRechargeBizSceneStrategyConfig` 按 `bizSceneCode` 路由到具体策略类
- **核心策略类**：
  - `ShoppingCardRechargeInfoStrategy` — 结算即买即用（购物卡+E卡）主策略
  - `ShoppingCardRechargeInfoSimpleStrategy` — 简化版推档位
  - `ShoppingCardRechargeInfoQueryAndRecommendStrategy` — 查询+推荐组合
  - `ShoppingCardRechargeInfoStrictSelectStrategy` — 严选模式
  - `CardRightRechargeInfoStrategy` — 商详卡权益楼层
  - `MonthlyCardRechargeInfo*Strategy` — 月卡相关

[core:代码分析 RecommendRechargeInfoService.java]

## E卡与购物卡推档位核心差异

> **关键架构点**：E卡和购物卡共用同一组策略类，主链路分流实际靠**查档位并发3路**（E卡促销由独立第3路 `queryGiftCardPromotionInfoStrategy` 并发查询）+ **cardType 枚举**（E卡 cardType="3"，`hasECard` 判定触发 needValidNewUser）。`SubPropertyTypeEnum.isGiftCard` 字段确存在（E卡=true / 购物卡=false），但主要用于红包域分流（`getHongbaoItemDto` 因 isGiftCard=true 返回 null），并非主链路 if 分支。

| 维度 | E卡（subType=3, isGiftCard=true） | 购物卡（超市卡/时尚卡等, isGiftCard=false） |
|------|------|------|
| **活动查询** | `QueryGiftCardPromotionInfoStrategy` → `myGiftCardServiceRpc.queryGiftCardPromotionInfo` | `QueryGiftCardRechargeInfoStrategy` → 激励系统 |
| **赠品类型** | `BONUS_CARD_GROUP=3`（赠品是E卡） | `BONUS_HONG_BAO_GROUP=1`（赠品是红包） |
| **赠金验资** | `myGiftCardServiceRpc.checkPromotionToken`（礼品卡促销token校验） | `hongBaoSendServiceRpc.validateHbRule`（红包领取资格校验） |
| **红包系统** | **不走**（getHongbaoItemDto 因 isGiftCard=true 返回 null） | **走**（构建 HongbaoItemDto） |
| **新人标触发** | SimpleStrategy 中检测到 E 卡直接设 needValidNewUser=true | SimpleStrategy 中纯购物卡不触发，需命中试金石实验 |
| **提单校验匹配** | 根据 stepId（ruleId）匹配档位 | 根据充值金额+赠金金额一致匹配档位 |

[core:代码分析 CommonRechargeInfoServiceImpl.java 第1122行、ShoppingCardRechargeInfoSimpleStrategy.java 第106行]

## 推档位前置条件（逐条）

以 `ShoppingCardRechargeInfoStrategy` 为准：

1. **DUCC场景配置存在** — `RecommendRechargeBizSceneConfig` 非空且 `supportedRechargeActivityTypeSet` 非空 [core:代码 第70-73行]
2. **待支付金额>0** — `param.getOrderExtVo().getPayAmount() > 0`（或配置 allowPayAmountZero=true）[core:代码 第76-79行]
3. **入参屏蔽规则未命中** — QLExpress规则引擎检查支付工具(usePayTools)、支付方式(payWays)、虚拟资产(virtualAssetTypes)、费用项(costItems) [core:代码 RechargeHelper.java 第1367-1400行]
4. **卡类型匹配活动类型** — E卡对应 `ECARD_NORMAL_RECHARGE`(cardType="3", positionCode=32) [core:代码 第90-94行]
5. **未命中B-Pin屏蔽** [core:代码 第96-100行]
6. **SKU可用卡列表非空** — 调礼品卡系统 `queryAllCardsBySkus` [core:代码 第110-117行]
7. **试金石实验分流** — `doDecideCalMode` 决定是否使用算法档位，同时可设置 needValidNewUser=true [core:代码 CommonRechargeInfoServiceImpl 第3281-3337行]
8. **新人标校验**（条件性）— 调 `newUserTagsExport.batchValidUser`（营销标签系统），**卡中台自行调用，非结算传入** [core:代码 + PM纠正 2026-06-11]
9. **查询充值档位** — E卡调 `queryGiftCardPromotionInfo`，购物卡调激励系统 [core:代码]
10. **验资校验** — E卡走 `checkPromotionToken`，购物卡走 `validateHbRule` [core:代码]

## 新人标获取方式

- **调用方**：卡中台自行调用，非结算传入
- **接口**：`UserResourceRpc.batchValidUser` → `NewUserTagsExport.batchValidUser`（京东用户营销标签系统）
- **参数映射**（`SubPropertyTypeNewUserParamEnum`）：
  - E卡: newUserParam="ecard", midSpecified=false
  - 超市卡: "1"
  - 时尚卡(品牌购物卡): "2", midSpecified=true
  - 健康卡: "3"
  - 家装卡: "4"
  - 图书卡: "5"
  - 健康品牌卡: "6", midSpecified=true
- **触发条件差异**：
  - `ShoppingCardRechargeInfoSimpleStrategy/CardRightRechargeInfoStrategy`: E卡存在直接触发
  - `ShoppingCardRechargeInfoStrategy`: 通过 doDecideCalMode 命中试金石实验时触发
  - `QueryAndRecommendStrategy/StrictSelectStrategy`: 没有新人标逻辑

[core:代码分析 UserResourceRpcImpl.java 第201-225行, SubPropertyTypeNewUserParamEnum.java]

## 商详卡权益楼层（代码细节）

- **策略类**：`CardRightRechargeInfoStrategy`
- **与即买即用的差异**：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定
- **每类卡返回一张的PK**：同活动类型下多张卡时，按力度比取 max 胜出；力度比相同则取 actId 更大的一张。力度比 =（赠金 + 本次活动赠金）÷（本金 + 本次充值本金）

[core:代码分析 CardRightRechargeInfoStrategy.java#doDecideCardWithRechargeInfo]

## 推档位业务场景码枚举（ExportRecommendRechargeBizSceneEnum）

> bizSceneCode 是路由策略的入参。购物卡/E卡/通用相关 13 个（非月卡），判场景归属时用。

- 结算即买即用：`checkOutWithRechargeShoppingCard`(购物卡)、`...V2`、`...V3`(品牌饭卡)、`checkOutWithRechargeShoppingCardFromPDP`(商详指定卡进结算)、`checkOutWithRechargeShoppingCardFromJMJY`(即买即用指定卡进结算)、`checkOutWithRechargeECard`(E卡)
- 推荐/展示：`pdpShoppingCardRechargeInfoRecommend`(商详推购物卡档位)、`cartShoppingCardRechargeInfoRecommend`(购物车推档位)、`cardRecommendFromJmjy`(即买即用推荐卡校验档位)、`cardRightRecommendFromDSJ`(到手价卡权益)、`cardMixRecommendFromPDP`(商详混合推荐)、`cardRecommendFromAIShopping`(AI购推购物卡)、`groupRecommendRechargeInfoFromCart`(购物车分组推荐)
- 品牌饭卡到手价类(DSJ)与月卡类场景另计（月卡疑似 meal-card 域，不在本域展开）

[core:代码分析 ExportRecommendRechargeBizSceneEnum.java]

## 购物卡各卡种激励系统参数映射

> brandType=4 的购物卡共用同一组策略类（ShoppingCardRechargeInfoStrategy 等），各卡种通过不同 positionCode 调激励系统获取各自档位配置。具体走固定/贴边/算法哪种策略取决于试金石实验和DUCC场景配置，代码层面不硬编码。[来源:代码分析 RechargeActivityTypeEnum.java + PM确认 2026-06-12]

| 卡种 | subTypeId | positionCode（即买即用） | positionCode（商详卡权益） | 备注 |
|------|-----------|----------------------|----------------------|------|
| 超市卡 | 1081 | 3 (JMJY) | 7 (CardRight) | 普通充值positionCode=1只查询不充值 |
| 时尚卡 | 1082 | 5 | — | — |
| 外卖卡 | 1084 | 8 | — | — |
| 健康卡 | 1085 | 9 | — | — |
| 家装卡 | 1086 | 11 | — | — |
| 图书卡 | 1087 | 13 | — | — |
| 健康品牌卡 | 1088 | 9 | — | 与健康卡共用positionCode |
| 外卖品牌卡 | 1089 | 8 | — | 与外卖卡共用positionCode |
| E卡 | 3 | 32（不走激励） | — | 走礼品卡系统 queryGiftCardPromotionInfo |

> **positionCode 有 V2/膨胀金变体，需 (positionCode + cardTypeCode) 联合定位**（`getRechargeActivityTypeEnumByPositionCodeAndCardType`）：超市普通充V2 `mktNormalRechargeV2`(pos15)、超市转赠 `marketProTransferRecharge`(pos16)、时尚膨胀金转 `fashionExpansionTransferRecharge`(pos6)、健康膨胀金转 pos10、家装膨胀金转 pos12、图书膨胀金转 pos14。上表 positionCode 为各卡种基础即买即用值，同一 positionCode 会被多卡种/活动变体复用。[core:代码分析 RechargeActivityTypeEnum.java]

## 商详混合推荐策略（CardMixRecommendForPDPStrategy）

> 新建于 2026-05-06，商详页"活动楼层 + 可再享楼层"混合推荐专用策略。

- **策略类**：`CardMixRecommendForPDPStrategy`，通过 `getCardMixRecommendForPDPOn()` 开关控制降级
- **接口入口**：`GroupRecommendRechargeInfoService.doBusiness()` → 按 `bizSceneCode` 路由策略名
- **入参类型**：`GroupRecommendRechargeInfoParam`，核心字段 `recommendGroupInfoMap: Map<分堆key, RecommendGroupInfo>`
  - 每个分堆：`productVOList`（商品列表）+ `targetCardInfoVoList`（目标卡类型列表）
- **两个楼层 key**（`Constants` 常量）：
  - `PDP_ACTIVITY_FLOOR` — 活动楼层，**必须有可用活动才返回**
  - `PDP_KEZAIXIANG_FLOOR` — 可再享楼层，**有可用卡即返回，不依赖活动**
- **子配置机制**：主 `RecommendRechargeBizSceneConfig` 通过 `subMixRecommendBizSceneCodeSet` 持有多个子 bizSceneCode，每个子 bizScene 对应一个楼层的独立配置

[core:代码分析 CardMixRecommendForPDPStrategy.java 2026-05-06]

### 可再享楼层（PDP_KEZAIXIANG_FLOOR）选卡规则（代码固化）

过滤候选卡：目标卡类型 + sku 可用（取并集：方法 `buildAvailableCardMidsWithIntersection` 名含"交集"实为并集，addAll 任一SKU可用即纳入）+ 余额 > `balanceFloorLimitMapForCardType` 配置下限

从候选卡中决策1张：

1. **购物卡优先**；无购物卡时兜底推余额最大的 E 卡（相同余额取 cardId 最小）
2. **存在余额 > 待支付金额的购物卡时**（coverCards）：品类PK（图书1087>家装1086>健康1085>超市1081）→ 力度PK（赠金/本金比，scale=8 HALF_UP，纯赠金=99999999）→ 最早临期赠金PK → 余额PK → 品牌卡优先 → cardId 最小
3. **购物卡余额均 ≤ 待支付金额时**：品类PK → (待支付 < 120元：先卡控卡总余额>3元，再取纯赠金卡（本金≤0 且 赠金>0）优先，多张取赠金最大；≥120元：直接余额PK) → 品牌卡优先 → cardId 最小
4. 最终**仅返回1张**

[core:代码分析 CardMixRecommendForPDPStrategy.java#chooseKzxTargetCard, #chooseWhenCoverCardsExist, #chooseWhenAllCardsNotCover]

### 活动楼层（PDP_ACTIVITY_FLOOR）选卡规则（代码固化）

三重过滤（满足全部才保留）：
1. 卡类型在该楼层 `targetCardInfoVoList` 指定范围内
2. 卡在当前 sku 可用集合内（`skuUuid2SuitCardMidMap`）
3. 卡上关联的 `RECHARGE_ACTIVITY_ID` 在本次查询到的活动列表内

满足条件的卡**可返回多张**，最终需有活动才输出结果。

[core:代码分析 CardMixRecommendForPDPStrategy.java#getTargetCardForActivityFloor]

## E卡推档位枚举（RechargeActivityTypeEnum）新增

| 枚举名 | code | positionCode（激励入参） | actCode | cardType | 说明 |
|--------|------|----------------------|---------|---------|------|
| `ECARD_NORMAL_RECHARGE` | ecardNormalRecharge | 32 | null | "3" | E卡即买即用（原有） |
| `ECARD_NORMAL_RECHARGE_FOR_CART` | ecardNormalRechargeForCart | **4** | 1 | "3" | E卡购物车推荐（新增 2026-05） |

- 两个枚举均调用 `QueryGiftCardPromotionInfoStrategy` → `myGiftCardServiceRpc.queryGiftCardPromotionInfo`，传 `promotionType=positionCode`
- 礼品卡系统侧 `promotionType=32` 和 `promotionType=4` 是两个独立促销 position，但 RPC 层处理结果走同一 `buildEJmjyGiveInfo` 路径

[core:代码分析 RechargeActivityTypeEnum.java#336, QueryGiftCardPromotionInfoStrategy.java#97, MyGiftCardServiceRpcImpl.java#1105]

## 新增配置项（RecommendRechargeBizSceneConfig）

| 字段 | 类型 | 默认值 | 作用 |
|------|------|--------|------|
| `subMixRecommendBizSceneCodeSet` | `Set<String>` | 空集合 | 混合推荐子 bizSceneCode 集合，`CardMixRecommendForPDPStrategy` 必须非空 |
| `balanceFloorLimitMapForCardType` | `Map<String,BigDecimal>` | null | 可再享楼层余额下限，key=卡 subTypeId，value=最低余额 |
| `skipGiftCardCheck` | `Boolean` | false | 跳过 `giftCardQueryServiceRpc.validateGiftCard` 校验，改用预填充结果（`doPreFillCardCheckResultIntoRechargeInfo`） |
| `needCardInfoForSimpleMode` | `Boolean` | false | `ShoppingCardRechargeInfoSimpleStrategy` 是否在结果中返回卡信息 |
| `ignoreFee` | `Boolean` | false | 是否忽略费项配置查询。为 true 时给查卡参数打 `IGNORE_FEE` 标记，跳过费项配置查询环节 [core:代码 RecommendRechargeBizSceneConfig.java#188-190, CommonRechargeInfoServiceImpl.java#1712-1714] |

[core:代码分析 RecommendRechargeBizSceneConfig.java, CommonRechargeInfoServiceImpl.java#544]

## 档位筛选开关（stepFilterFlag）

- `ExpKeyConstants.STEP_FILTER_FLAG = "stepFilterFlag"`
- `CardMixRecommendForPDPStrategy` 和 `ShoppingCardRechargeInfoSimpleStrategy` 的 `getRechargeInfoQueryParamExt` 中均将此 key 设为 `true` 传入激励查询，触发激励侧档位过滤逻辑

[core:代码分析 CardMixRecommendForPDPStrategy.java#1175, ShoppingCardRechargeInfoSimpleStrategy.java]

## 上下游依赖（RPC 接口层）

| 方向 | 系统/模块 | RPC 接口 |
|------|----------|---------|
| 下游（数据源） | 礼品卡系统 | `myGiftCardServiceRpc.queryAllCardsBySkus`、`queryGiftCardPromotionInfo`、`checkPromotionToken` |
| 下游（数据源） | 红包系统 | `hongBaoSendServiceRpc.validateHbRule` |
| 下游（数据源） | 激励系统 | 购物卡充值档位+预占库存 |
| 下游（数据源） | 营销标签系统 | `NewUserTagsExport.batchValidUser` |
| 下游（数据源） | AI算法服务 | `InferenceService.queryModelPredict` |

[core:代码分析 virtual-card-sdk RPC依赖]

## 档位计算方法（calculateVersion 版本分发机制）

> 推档位的"算什么/怎么算"由 `calculateVersion`（计算方法版本号）决定。每个版本是一个独立计算函数，注册在 `RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionMap`（key=版本号，value=计算函数）。同一组策略类共用这套版本库，**具体卡种/场景走哪个版本由配置和试金石实验决定，代码不硬编码卡种↔版本绑定**。

### 版本号选取优先级（getTargetPriceInfo 内）

1. **入参显式指定** — `targetCardInfoVo.getCalculateVersion()`（按 cardCategory 映射，见 `getCalculateVersionMapForCardType`）非空时，直接用该版本，**优先级最高** [core:代码 CommonRechargeInfoServiceImpl.java#204-206, RechargeHelper.java#1419]
2. **试金石实验结果** — `doDecideCalMode` 命中实验时写入 `targetCalVersion`（按 activityType.code 映射）[core:代码 #3324-3332]
3. **DUCC 场景配置** — 按 `bizSceneCode + activityType.code` 组装 strategyKey 查 `calculateRechargeStrategy` [core:代码 #197-201]
4. **兜底 V0** — 找不到策略时回退版本0（返回全部档位不计算）[core:代码 #207-211]
5. **特殊：算法外调标记** — `calculateVersion == ALGORITHM_CAL_MARK_VERSION(=1024)` 时不走本地计算函数，改走 `getTargetPriceInfoWithAlgorithm` 实时调 `algorithmRpc.calPrinceInfo` 外部算法服务 [core:代码 #143, #3239-3243, #266-271]

### 四类计算策略（按代码行为归并）

| 计算策略 | 代表版本 | 核心行为 | 返回档位数 |
|---------|---------|---------|-----------|
| **固定档位（取最接近）** | V1/V2/V5/V8/V14/V15 | 从激励/礼品卡返回的固定档位里，过滤无赠金档位，选"本金+赠金 ≥ 计算金额 且 充值金额最小"的一档 | 1 张 |
| **固定档位（返回全部/筛选）** | V0/V3/V4/V9 | V0 原样返回全部；V3 按金额上限/实名/本金余额上限多重过滤后返回多档；V4 仅保留有赠金档位 | 多张 |
| **贴边档位（algorithm 计算）** | V12/V16/V101/V102 | 取贴边策略档位（`getWeitPrice`/`getAlgorithmPrice`），按比例实时算赠金，金额贴合待支付额 | 1 张 |
| **算法外调（实时 RPC）** | 1024 | 调外部算法服务 `algorithmRpc.calPrinceInfo` 返回算法定档 | 由算法决定 |

### 关键计算细节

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
- **可再享楼层版本（V17）**：不校验赠金/实名，仅按"待支付-余额"找大于该金额的最小档，超最大档返回最大档，低于最小档返回最小档 [core:代码 #1699-1757]
- **最大折扣力度版本（V18，2026-07 新增）**：只从**有赠金**的档位里选（无赠金档位、本金≤0、本金+赠金≤0 的档位先过滤掉），逐档算「折扣力度 = 本金 ÷（本金+赠金），scale=10 HALF_UP」取力度**最大**的一档；若多档力度并列，取其中**充值本金最低**的一档。不校验实名、不做金额贴合，纯按力度择优返回单档 [core:代码 #1774-1826, 注册 #94-95 version=18]

## 推档位策略类职责对比表

> 7 个策略类共用 `recommendRechargeInfo` 入口，由 DUCC `RecommendRechargeBizSceneStrategyConfig` 按 `bizSceneCode` 路由。差异集中在：是否过试金石实验、是否查新人标、是否做提单校验、入参强校验项、返回结构。

| 策略类 | 触发场景 | 走试金石实验(doDecideCalMode) | 查新人标(validNewUser) | 提单校验 | 入参强校验 | 返回结构 |
|--------|---------|:---:|:---:|:---:|---------|---------|
| `ShoppingCardRechargeInfoStrategy` | 结算即买即用主策略（购物卡+E卡） | ✅ 是 | ✅ 实验命中时触发 | ❌ | products | 多档位+模拟勾选试算结果 |
| `ShoppingCardRechargeInfoSimpleStrategy` | 简化版（如购物车/列表轻量推荐） | ❌ | ✅ E卡存在直接触发 | ❌ | products | 档位列表（可配 needCardInfoForSimpleMode 带卡信息） |
| `ShoppingCardRechargeInfoQueryAndRecommendStrategy` | 查询+推荐组合 | ❌ | ❌ 无新人逻辑 | ❌ | products | 档位列表 |
| `ShoppingCardRechargeInfoStrictSelectStrategy` | 严选模式（指定卡/活动精确匹配） | ❌ | ❌ 无新人逻辑 | ❌ | products | 全档位 SDK 计算结果+模拟勾选(selectVirtualCardMix) |
| `ShoppingCardRechargeInfoCheckStrategy` | **提单前校验**（下单前核对前端选定档位） | ✅ 是 | ❌ | ✅ 1:1 严格核对 | products + **rechargeStepInfoVos + selectVirtualCards** | 校验通过/失败（活动数、档位数、本赠金、stepId 逐项核对） |
| `CardRightRechargeInfoStrategy` | 商详卡权益楼层 | ❌ | ✅ E卡存在直接触发 | ❌ | products | 档位列表（跳过费项/支付方式/虚拟资产前置） |
| `CardMixRecommendForPDPStrategy` | 商详活动楼层+可再享楼层混合推荐 | ❌（楼层级独立子配置） | — | ❌ | recommendGroupInfoMap | 双楼层 Map（活动楼层多张/可再享楼层1张） |

**关键差异说明**：

- **提单校验（CheckStrategy）匹配口径**：礼品卡活动（含E卡）按 `stepId(=rechargePriceId)` 匹配档位；购物卡按"充值金额+赠金金额一致"匹配（`checkPriceMatch`）。匹配后 `checkRecommendRechargeInfo` 再做强一致校验——活动数量、档位数量必须唯一且 1:1，本金/赠金/memberId/activityId 全等，否则返回"档位信息不匹配/数量不一致"等失败 [core:代码 ShoppingCardRechargeInfoCheckStrategy.java#174-452]
- **严选模式（StrictSelectStrategy）**：查卡只取第一个匹配，调 `doMatchAndFilterRechargeInfoResult` 按入参 `targetCardInfoVos` 过滤，最后 `selectVirtualCardMix` 做模拟勾选试算，输出全档位即买即用计算结果 [core:代码 ShoppingCardRechargeInfoStrictSelectStrategy.java#100-160]
- **降级开关**：所有购物卡策略 `degradation()` 统一受 `metaData.isRecommendShoppingCardRechargeInfoSwitch()` 控制，开关关闭即降级 [core:代码 #203-206]
- **信用充默认勾选（selectRechargePrice）**：仅信用饭卡（首档 supportCreditRecharge=true）且传功能标 `FUNCTION_MARK_GET_SELECT_RESULT` 时做模拟勾选试算；判"一单回本"——赠金抵扣 < creditRechargeFee 则 CAN_COVER_MARK=false，不默认勾选。默认勾选 = 卡支持默认勾选 && 可一单回本。开关 `isEnableSelectRechargePrice()` 关闭则整步跳过 [core:代码分析 selectRechargePrice]

[core:代码分析 ShoppingCardRechargeInfo{Strategy/Simple/QueryAndRecommend/StrictSelect/Check}Strategy.java + CardRightRechargeInfoStrategy.java]

## doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）

> 决定本次推档"用算法/贴边还是固定档位"的核心分流方法。仅 `ShoppingCardRechargeInfoStrategy` 和 `ShoppingCardRechargeInfoCheckStrategy` 调用。

**前置闸门**：`config.getSupportAlgorithm() != true` 直接返回——该场景不支持算法档位，全部走固定档位 [core:代码 #3282-3284]

**分流步骤**（按 pin + bizSceneCode 取试金石配置 `ShoppingCardRecommendTouchstoneConfig`）：

1. 配置缺失（实验名映射/场景计算模式映射/计算方法映射任一为空）→ 整体不分流，走默认 [core:代码 #3292-3295]
2. 逐 `activityType` 处理：
   - 该活动类型未配实验名 → 取默认版本 `calculateMethodVersionMapForActivityType[actType]`
   - 实验流量层未配参数组 → 走默认
   - 命中实验：`TouchstoneUtil.getJmjyGroupKey(pin, 实验名...)` 得**实验分组 key** → `sceneCodeAndCalModeMap[分组key]` 得**计算模式 calMode** → `actTypeCalModeAndCalMethodMap[actType][calMode]` 得**目标版本号** [core:代码 #3299-3332]
3. **命中实验的副作用**（三个开关同时置 true）：
   - `setCalWithTargetVersion(true)` — 用实验选出的版本计算
   - `setNeedValidNewUser(true)` — **触发新人标校验**（这是主策略 E卡/购物卡新人标的触发来源）
   - `setNeedQueryAlgorithmRechargeInfo(true)` — 向激励/礼品卡侧追加查询算法档位 [core:代码 #3333-3335]

**实验选了算法版本但仍回退默认的兜底**（`checkNeedUseDefaultVersion`，发生在实际计算时 #3258-3275）：

- 非算法场景（needQueryAlgorithmRechargeInfo≠true）→ 不回退
- 活动属于"新人活动/加榜活动"（`NEED_USE_DEFAULT_CAL_MODE_SCENE`）→ 强制回退默认版本
- 活动实际不含算法档位（`getAlgorithmPrice` 为空）→ 回退默认版本

即：**试金石实验决定"想用哪个版本"，但运行时若活动无算法档位或属新人/加榜场景，会被强制拉回默认固定版本**。

[core:代码分析 CommonRechargeInfoServiceImpl.java#3258-3338]

---

## 充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用）

> 购物卡充值活动查询完成后，触发一次风控判断，命中风控则**抹掉本次返回的所有卡所有档位的赠品信息**（赠金置 0、清空赠品、打风控标记）。2026-07 把此逻辑从老的购物卡充值查询策略（QueryGiftCardRechargeInfoStrategy）抽出为公共 helper，**老链路与新的按商家 ID 查充值活动链路共用同一份实现**，避免两份漂移。风控抹赠金的完整机制（短路条件/主流程/抹除范围）详见 shop-display 域 §17.4。

**本域相关点**：
- 老策略 `QueryGiftCardRechargeInfoStrategy` 的 `checkAndPromotionRechargeInfoList` 现改为一行委托 helper，对内调用点签名不变。
- 风控入参的**风控场景 riskScene** 由推档入口位置（position）+ 卡类型推出；是否"投资金渠道"由卡品牌 ext 中 investmentCapital 标识决定。
- **抹除触发判定**：仅当风控 RPC 明确返回不通过（data==FALSE）才抹赠金；data==null（风控语义不明）保守视为通过、**不抹**。与下方 catch(Throwable) 异常兜底同属"风控不可用≠风控失败"设计的两个分支。
[core:代码分析 RechargeRiskHelper.java checkAndEraseGift/84-117 buildPromotionRiskParam/129-168 supportInvestmentCapital/197-212]
[core:代码分析 QueryGiftCardRechargeInfoStrategy.java checkAndPromotionRechargeInfoList 快照43de5317c重构为委托]

> 🔧 待产研讨论（语义变更）：风控 RPC **异常兜底语义变了**——老逻辑异常会让整个查询返回系统异常；新 helper 内 catch（Throwable），异常时不抹除、返回原始赠金（风控不可用≠风控失败）。研发已标"待 PRD 签字"，详见 shop-display §17.4。

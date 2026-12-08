# Core 知识：推荐域

> 来源：virtual-card-sdk 代码分析 + 研发文档。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-12-08（代码快照 872c5a57a6a189fc1af74974635ebdd4bd82347e，2026-11-18；本次应用详见 docs/knowledge-updates/2026-12-07/realprd-applied.md。主要增量：V25/V26、SimpleStrategy 算法档查询、非礼品卡三段式提单匹配、月卡活动过滤与 extMap 透传。上一快照 d64d594a 的既有事实除本报告命中项外仍保留）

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
  - `CardBalanceActivityRecommendStrategy` — 订单列表卡推荐（2026-11 新增，挂 `GroupRecommendRechargeInfoService`，按 DUCC `recommendStrategyName` 路由）[core:代码分析 2026-11]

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
| **提单校验匹配** | 根据 stepId（ruleId）匹配档位 | 三段式：先本金+赠金精确匹配；空后按入参 stepId 对类型 3/2/5 的算法赠金做本金闭区间+赠金上下限匹配并覆盖入参本赠金；仍为空才走原兜底。type=4 不走区间覆盖 |

[core:代码分析 CommonRechargeInfoServiceImpl.java 第1122行、ShoppingCardRechargeInfoSimpleStrategy.java 第106行；2026-12 增量 ShoppingCardRechargeInfoCheckStrategy.java:195-237、RechargeHelper.java:3018-3070，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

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
  - `ShoppingCardRechargeInfoStrategy`: 通过 doDecideCalMode 命中试金石实验时触发（2026-11 起改为按活动独立配置，是否触发新人标查询可配，见 doDecideCalMode 章节）
  - `QueryAndRecommendStrategy/StrictSelectStrategy`: 没有新人标逻辑
- **E卡按历史单数分层查询（2026-11 新增）**：E卡即买即用场景生成新人校验入参时，除基础条（historyOrderNo=0 判 isNew）外**固定追加 historyOrderNo=1/2/3/4 四条查询**（ECARD_JMJY_HISTORY_ORDER_NOS={1,2,3,4}，4=『4单及以上』哨兵），NewUserValidDTO/UserMarketingValidResultDTO 新增 historyOrderNo、marketingId 字段；结果转换由『拆 resultMap key 反推』改为『按入参 marketingId 回查』，historyOrderNo≠null 时写入 bizConfigs[user_marketing]。marketingId 拼法：礼品卡=subTypeId_historyOrderNo，非礼品卡=subTypeId_mid_historyOrderNo。营销标签系统需按 (subType, mid, historyOrderNo) 三元组打标。V20 用 historyOrderHitMap（1/2/3/4→validNew）做 crowd 三元组历史单数交集匹配，0/1/2/3 全未命中时兜底置 4=true [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3833-3930, UserResourceConvert.java:227-300, NewUserValidDTO.java:17-28, EcardJmjyV20Service.java:557-590]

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
| E卡 | 3 | 32（不走激励） | — | 走礼品卡系统 queryGiftCardPromotionInfo；2026-11 新增小金库充超市卡渠道（见下） |

> **positionCode 有 V2/膨胀金变体，需 (positionCode + cardTypeCode) 联合定位**（`getRechargeActivityTypeEnumByPositionCodeAndCardType`）：超市普通充V2 `mktNormalRechargeV2`(pos15)、超市转赠 `marketProTransferRecharge`(pos16)、时尚膨胀金转 `fashionExpansionTransferRecharge`(pos6)、健康膨胀金转 pos10、家装膨胀金转 pos12、图书膨胀金转 pos14。上表 positionCode 为各卡种基础即买即用值，同一 positionCode 会被多卡种/活动变体复用。注意：超市『送礼』与普通充值共用 pos1（V2 时 pos15），靠 actCode=5 区分，无独立 pos2。[core:代码分析 RechargeActivityTypeEnum.java]

### 小金库充超市卡（2026-11 新增枚举）

- `RechargeActivityTypeEnum` 新增 `CASHBOX_MARKET_RECHARGE`("cashboxMarketRecharge", positionCode=17, actCode=5, cardTypeCode=1, orderTypeCode=16, orderChannel=SUPER_MARKET_XJK, orderBusiness="7", subType=1081 超市卡, riskSceneType=1, businessType=7)，支持 PRE_ALLOCATE/CANCEL_PRE_ALLOCATE/ORDER/GET_URL/SEND_UPDATE_MSG。`ExportRechargeActivityTypeEnum` 同步新增。这是第5个超市卡充值变体渠道（小金库），与普通 pos1/V2 pos15（actCode null）、送礼 pos1/pos15（actCode=5）、pro转充 pos16 并列，按 (positionCode=17 + cardType) 联合定位。BRD 提『小金库充值』现状已有枚举承载 [core:代码分析 2026-11 RechargeActivityTypeEnum.java:310-315, ExportRechargeActivityTypeEnum.java:43]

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
- **商品按 skuUuid 去重（2026-11 新增）**：`getRecommendRechargeInfoParam` 转换参数时对商品列表去重——优先 skuUuid（多群组下比 skuId 更细），空回退 skuId，两者皆空不参与去重保留原样，保留首次出现。同 sku 多群组重复入参不再导致查卡/档位重复计算。选卡 PK 规则（品类→力度→临期→余额→品牌→cardId）与阈值（3元/120元/纯赠金优先）未变 [core:代码分析 2026-11 CardMixRecommendForPDPStrategy.java:1077-1110]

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

## 档位筛选开关（stepFilterFlag）

- `ExpKeyConstants.STEP_FILTER_FLAG = "stepFilterFlag"`
- **2026-11 起已是全部推档位策略统一行为**：CardMix/Simple/GroupRecommend/CardRight/ShoppingCardRechargeInfoStrategy（存量）+ 提单校验 `ShoppingCardRechargeInfoCheckStrategy`（本次新增，#349）均将此 key 设为 `true` 传入激励查询，触发激励侧档位过滤逻辑。提单校验查档位也走档位过滤 [core:代码分析 2026-11 ShoppingCardRechargeInfoCheckStrategy.java:349, ShoppingCardRechargeInfoStrategy.java:234, CardMixRecommendForPDPStrategy.java:1261, GroupRecommendRechargeInfoStrategy.java:740]

## 上下游依赖（RPC 接口层）

| 方向 | 系统/模块 | RPC 接口 |
|------|----------|---------|
| 下游（数据源） | 礼品卡系统 | `myGiftCardServiceRpc.queryAllCardsBySkus`、`queryGiftCardPromotionInfo`、`checkPromotionToken` |
| 下游（数据源） | 红包系统 | `hongBaoSendServiceRpc.validateHbRule` |
| 下游（数据源） | 激励系统 | 购物卡充值档位+预占库存 |
| 下游（数据源） | 营销标签系统 | `NewUserTagsExport.batchValidUser` |
| 下游（数据源） | AI算法服务 | `InferenceService.queryModelPredict` |
| 下游（数据源） | 标签匹配服务（label-match-server） | `IRuleMatchServiceRpc.queryCrowdMatchInfo`（人群池圈人，2026-11 新增防腐层：domain=9、sourceCode=63192、code=200 才成功、pass==1 才算命中、缺失池转 false、仅请求池回填不扩大授权范围）[core:代码分析 2026-11 RuleMatchServiceRpcImpl.java:54-78] |

[core:代码分析 virtual-card-sdk RPC依赖]

## 档位计算方法（calculateVersion 版本分发机制）

> 推档位的"算什么/怎么算"由 `calculateVersion`（计算方法版本号）决定。每个版本是一个独立计算函数，注册在 `RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionMap`（key=版本号，value=计算函数）。同一组策略类共用这套版本库，**具体卡种/场景走哪个版本由配置和试金石实验决定，代码不硬编码卡种↔版本绑定**。

### 版本号选取优先级（getTargetPriceInfo 内）

1. **入参显式指定** — `targetCardInfoVo.getCalculateVersion()`（按 cardCategory 映射，见 `getCalculateVersionMapForCardType`）非空时，直接用该版本，**优先级最高** [core:代码 CommonRechargeInfoServiceImpl.java#204-206, RechargeHelper.java#1419]
2. **试金石实验结果** — `doDecideCalMode` 命中实验时写入 `targetCalVersion`（按 activityType.code 映射）[core:代码 #3324-3332]
3. **DUCC 场景配置** — 按 `bizSceneCode + activityType.code` 组合 strategyKey 查 `calculateRechargeStrategy` [core:代码 #197-201]
4. **兜底 V0** — 找不到策略时回退版本0（返回全部档位不计算）[core:代码 #207-211]
5. **特殊：算法外调标记** — `calculateVersion == ALGORITHM_CAL_MARK_VERSION(=1024)` 时不走本地计算函数，改走 `getTargetPriceInfoWithAlgorithm` 实时调 `algorithmRpc.calPrinceInfo` 外部算法服务 [core:代码 #143, #3239-3243, #266-271]
6. **E卡即买即用强制覆盖（2026-11 新增，插在 checkNeedUseDefaultVersion 之后、分派之前）** — E卡即买即用（ECARD_NORMAL_RECHARGE）且档位非空时，`overrideVersionForEcardJmjy` **无条件把 calculateVersion 强制改为 20**，完全接管不依赖 DUCC 实验选版本、不走静态表。注意：该覆盖发生在 checkNeedUseDefaultVersion 的『新人/加榜活动强制回退』判定之后，因此**该回退对 E卡即买即用场景失效**（无论实验/配置选了什么、是否触发回退，最终都走 V20）[core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3366-3400, 3445]

### 四类计算策略（按代码行为归并）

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
- **V26 月卡升档选档（2026-12 新增）**：静态表注册 `26→getTargetPriceInfoV26`，活动须 `supportMonthlyCard=true`。候选档须同时支持代我充、赠金>0、通过实名门槛且本赠金覆盖计算金额；候选集为空直接返回空，**不走 V13 最大档兜底**。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:166-167,1237-1389，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
  - **排序范围不等于候选集**：从全部档位中取有赠金且支持代我充的档，按 `gift/(recharge+gift)` 以 scale=4、HALF_EVEN 计算比例，BigDecimal.compareTo 去重后升序取第二小；只有一个比例时取唯一值，同比例档取本金最小者。
  - **回退与守门**：第二小不在候选集时直接回退候选集最小本金档并跳过守门；第二小在候选集时才执行双守门，本金 >= `guardRechargeAmountThreshold` 或比例 > `guardGiftRatioThreshold` 任一命中即回退候选集最小本金档，不二次守门。阈值默认与非法值处理见"新增配置项"。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:1364-1380,1404-1457,1471-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **可再享楼层版本（V17）**：不校验赠金/实名，仅按"待支付-余额"找大于该金额的最小档，超最大档返回最大档，低于最小档返回最小档 [core:代码 #1699-1757]
- **最大折扣力度版本（V18，2026-07 新增）**：只从**有赠金**的档位里选（无赠金档位、本金≤0、本金+赠金≤0 的档位先过滤掉），逐档算「折扣力度 = 本金 ÷（本金+赠金），scale=10 HALF_UP」取力度**最大**的一档；若多档力度并列，取其中**充值本金最低**的一档。不校验实名、不做金额贴合，纯按力度择优返回单档 [core:代码 #1774-1826, 注册 #94-95 version=18]

### E卡 V20 本地决策算法（2026-11 新增，EcardJmjyV20Service）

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

### 动态档位版本族（2026-11 新增：V19/V21/V22/V23/V24）

> 静态表 `calculateRechargeMethodVersionMap` 注册 19/21/22/23/24（注释明确 V20 迁独立 bean 不注册）。动态档位指活动下发档位带左右区间字段 + 本金上浮比例，共用『标签过滤→算法档区间命中→固定兜底』骨架，差异只在余额扣减口径与本金取整单位/方向。**BRD 问『某卡种动态档位』时精确对号：V19=超市卡商详可再享、V21=E卡简化版、V22=图书卡、V23=健康卡、V24=超市卡，不能拿 V24 答图书卡。** [core:代码分析 2026-11 RechargeInfoCalculateMethodHelper.java:142-151,1424,2024,2078,2130,2182,2271,2346,2426]

- **V19 超市卡商详可再享楼层**（#1424）：差值=payAmount−余额(未勾当前卡时)+additionAmount；候选须有左右区间字段+过实名门槛，**无赠金档保留参与区间划分、不前置过滤**；按 leftInterval 升序，diff≤最低档左界（含≤0）→最低档，diff>最高档右界→最高档，**区间 (l,r] 左开右闭**命中，落空隙不推；命中档向上顺延第一个有赠金档，以上均无赠金不推。与 V14 差异：diff≤0 仍参与选档、整体取消『本赠金覆盖差值』过滤（V14 有该过滤）
- **V21 E卡简化版**（#2024）：按 extMap userType 过滤（isNew 从 batchValidUser E卡 historyOrderNo=0 提取）+非固定档须有 rewardRate 的 OrderGiftInfo，`totalGiftAmount = round(rechargeAmountFloor × rate ÷ 100, 1)` 回填
- **V22 图书卡（#2078）/ V23 健康卡（#2130）**：已选卡全部余额修正基准金额（+折扣本金−本金余额+折扣子资产−子资产余额），diff≤0 不推；算法档命中走 fillDynamicTierAmounts——V22 本金向上取整到**元**（unit=1 CEILING）赠金 HALF_UP 到元，V23 本金向上取整到**十元**（unit=10 CEILING）赠金 HALF_UP 到元；未命中算法档走 selectFixedTierBySmallestPrincipal 固定兜底（与 V2 一致：赠金>0、未超实名门槛、本赠金覆盖差值中取本金最小档）
- **V24 超市卡**（#2182）：沿用 V14 仅未勾当前卡扣余额，动态本金赠金均 HALF_UP 到元；固定兜底对齐 V14：赠金>0/实名/区间非空/本赠金覆盖差值，左开右闭命中后命中档覆盖先命中档
- **共用候选筛选 selectDynamicTierCandidate**（#2271）：实名可见性 realNameStrategy（null/0 不限、1 仅已实名、2 仅未实名）→ 实验标签 strategyId 须与活动 touchstoneParamValue **精确相等** → 客群 tierCustomerType=13 须 crowdPoolMatchResult 明确 true（空/缺失/非 true 一律过滤）→ 非算法档收集为固定候选、算法档 **(l,r] 左开右闭**命中即返回
- **共用金额回填 fillDynamicTierAmounts**（#2346）：本金 = calculatedAmount × (1 + rechargeUpliftRatio ÷ 100) ÷ unit (scale=0) × unit；再过未实名门槛、(floor, threshold] **左开右闭**上下限；赠金 = 本金 × rewardRate ÷100 HALF_UP scale=0 且 >0；折扣展示 extMap DISCOUNT_RATE = 本金 ÷(本金+赠金) scale=2 HALF_DOWN

### 档位对象新增字段与档位类型扩展（2026-11）

- **档位 6 个新字段全链路透传**：rechargeUpliftRatio（本金上浮比例，百分数，动态档位必需）、realNameStrategy（0/1/2 实名可见策略）、strategyId（须与活动 touchstoneParamValue 精确相等）、tierCustomerType（仅 13 要求命中人群池）、tierCrowdPoolId；RechargeInfoVo 新增 touchstoneParamValue（活动级试金石命中值）。RPC 转换（MyGiftCardServiceRpcImpl→CardRechargeInfoConvertHelper→export RechargePriceInfo）均同步拷贝 [core:代码分析 2026-11 RechargePriceInfo.java:39-60,148-165; RechargeInfoVo.java:149-177; MyGiftCardServiceRpcImpl.java:337-341,397-421]
- **档位类型枚举扩展**：rechargePriceType 现为 1固定/2自定义/3算法/4动态固定档（DYNAMIC_FIXED_AMOUNT_GIFT_TYPE=4，语义『算法查询准入、固定金额推荐』）/5上浮（UP_PRICE_TYPE=5）[core:代码分析 2026-11 Constants.java:258,261,273,279,302]
- **提单匹配算法档判定**：getOrGenerateRechargePrice（RechargeHelper#2907）由 type∈{3,2} 扩为 **{3,2,5}** [core:代码分析 2026-11 RechargeHelper.java:2907-2924]
- **算法查询档位类型集合**：由 {1,2,3} 扩为 **{1,2,3,4}**（needQueryAlgorithmRechargeInfo=true 时同时请求动态档与 type=4 固定档）[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java:397-400,416-421]
- **档位计算上下文第三维**：CalculateStrategyParams/RechargeInfoRecommendModel 新增 crowdPoolMatchResult（Map<池ID,Boolean>，仅明确 true 表示命中）+ monthlyUsageResult（月卡计次挂载点）；calculateRechargeInfoWithTarget/calculateRechargeInfo 均回填 [core:代码分析 2026-11 RechargeInfoCalculateMethodHelper.java:62-94; RechargeHelper.java:890-1130; CommonRechargeInfoServiceImpl.java:1854-1870,3379-3383]

### 档位人群池圈人（2026-11 新增）

> 档位可按人群池圈人（tierCustomerType=13 时要求命中）。链路（ShoppingCardRechargeInfoStrategy）[core:代码分析 2026-11 IRuleMatchServiceRpc.java:26; RuleMatchServiceRpcImpl.java:54-78; CommonRechargeInfoServiceImpl.java:3691-3782; ShoppingCardRechargeInfoStrategy.java:106-170]：

- 查卡前在线程池提交人群池查询（池列表来自本次准入活动并集去空去重），查卡+查活动完成后主线程汇合（THREAD_TIMEOUT 超时，异常写空 Map）
- **已提交查询但汇合为空=获取失败**，提前终止推荐返回『获取人群池结果流程异常』；**未提交（未配置池/参数缺失）不视为失败**，按未命中继续
- 档位消费侧：tierCustomerType=13 且 tierCrowdPoolId 空/结果缺失/非 true 一律过滤（未命中即过滤，非失败）
- DUCC：场景配置 needQueryCrowdPool（默认 false）+ MetaData.shoppingCardRechargeCrowdPoolMap（活动类型code→池ID列表）
- BRD 定性参考：『按人群池推档位』现状=配置+链路已具备，属复用；『新增人群维度』才是产品取舍

### 场景标实验过滤活动类型（filterActivityTypeByExperiment，2026-11 新增）

- 场景配置含 TouchstoneExperimentConfig（layerName+paramKey 均非空白才启用）时，取实验参数串按英文逗号切分（每段 trim、滤空、去重），与 supportedRechargeActivityTypeSet 求交集；**实验未启用/试金石失败/实验串为空均返回配置集合原样**（防御性拷贝，失败不缩范围）
- GroupRecommendRechargeInfoStrategy 已接入：活动类型集合由『配置集合』改为『实验过滤后集合』再走 B-Pin 屏蔽
- 用途：同一 DUCC 场景标可通过试金石实验动态收窄可推活动类型（如灰度某新活动类型），实验故障不阻断存量链路 [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3973-4055; GroupRecommendRechargeInfoStrategy.java:100-105; TouchstoneExperimentConfig.java:29]

## 推档位策略类职责对比表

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

### 订单列表卡推荐策略（CardBalanceActivityRecommendStrategy，2026-11 新增）

> 流程：截断（每组 maxRecommendSkuSizePerGroup 按序截断+总量 maxRecommendSkuSize 校验）→ 合并查卡查活动 → 档位计算（calculateVersion 按 getCalculateVersionMapForCardType，过滤被风控抹赠金 RISK_MARK 活动）→ 每组选1张卡 → 组装+文案。策略名 `cardBalanceActivityRecommendStrategy`，场景标 cardRecommendFromOrderList **未加进 ExportRecommendRechargeBizSceneEnum**（仅测试与注释出现），靠 DUCC 场景配置字符串路由 [core:代码分析 2026-11 CardBalanceActivityRecommendStrategy.java:55-706]。

- **零余额过滤**：extMap 固定写 ONLY_QUERY_ZERO_BALANCE_CARD_RECHARGE_INFO=true——构建查活动参数时跳过有正余额的 mid（hasPositiveCardBalance），仅零余额/无卡信息 mid 查活动。**正余额卡不带活动；零余额卡才带关联充值活动**
- **候选卡**：适用本组 SKU∪去重 + 命中本组 targetCardCategory +（正余额 或 有关联充值活动）
- **五级选卡排序**：有余额卡优先于活动卡 → 品牌卡(cardBrandType)优先 → 余额降序（活动卡按活动内最大赠金/本金比降序）→ 本组覆盖 SKU 数 → cardId 最小（数字 ID 左补零 40 位比较）
- **推荐文案/链接模板**：cardRecommendConfigMap（按 cardCategory）+ rechargeRecommendConfigMap（按 subType），占位符 {brandId}/{brandName URL编码}/{balance}/{rechargeAmount}/{totalGiftAmount}；模板空/引用字段缺失/替换后残留 { 均不下发该字段 [core:代码分析 2026-11 RechargeHelper.java:103-299]

### 跨分堆择一（CrossGroupDedupRuleEnum，2026-11 新增）

- 购物车分组推荐（GroupRecommendRechargeInfoStrategy）新增 `applyCrossGroupDedup`：场景配置 `crossGroupDedupRuleMapForCardType`（key=精确 subType，value=MIN/MAX/RANDOM，非法配置项逐项忽略并 warn）时，收集各组胜出卡 cardCategory 等于该 subType 的分堆（按 RecommendGroupInfo.bucketId 新字段），命中分堆>1 时按规则择一保留（MIN=保留 bucketId 最小、MAX=最大、RANDOM=任取不保证可复现），落败分堆整组从 targetCards 移除
- **无可比较 bucketId 时**（命中分堆 bucketId 全为 null）：**直接 return 不执行该 subType 的去重**（该 subType 各组独立保留），并非退化为任取
- BRD 说『同种卡只推一个坑位』时现状已支持，规则取值枚举 MIN/MAX/RANDOM [core:代码分析 2026-11 GroupRecommendRechargeInfoStrategy.java:159,231-309; CrossGroupDedupRuleEnum.java:20-46; RecommendGroupInfo.java:36-41]

[core:代码分析 ShoppingCardRechargeInfo{Strategy/Simple/QueryAndRecommend/StrictSelect/Check}Strategy.java + CardRightRechargeInfoStrategy.java]

## doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）

> 决定本次推档"用算法/贴边还是固定档位"的核心分流方法。仅 `ShoppingCardRechargeInfoStrategy` 和 `ShoppingCardRechargeInfoCheckStrategy` 调用。**2026-11 重写为双分支**。

**前置闸门**：`config.getSupportAlgorithm() != true` 直接返回——该场景不支持算法档位，全部走固定档位 [core:代码 #3282-3284]。**2026-11 新增前置短路：activityTypeCardSuitBalanceVoMap 为空直接 return（旧代码无此判断）** [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3470-3600]

**双分支（2026-11）** [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3470-3600,3643; ShoppingCardRecommendTouchstoneConfig.java:25-28; ActivityRechargeFlagConfig.java:22-30; RechargeCalFlags.java:23-31]：

- **新分支 doDecideCalModeWithFlagConfig**（配置了 `actTypeFlagConfigMap`，按活动类型，元素 ActivityRechargeFlagConfig=defaultFlags+calModeFlags Map<calMode,RechargeCalFlags>）：实验命中优先取该分组 calModeFlags，未命中/缺配回退活动 defaultFlags；**三标 calWithTargetVersion / needQueryAlgorithmRechargeInfo / needValidValidNewUser 独立配置**，任一 true 汇总到请求级且不覆盖已有 true。与旧行为差异：flagConfig 场景下实验**未命中仍会按 defaultFlags 开三标**并可回退活动默认版本（旧逻辑配置缺失是整体不分流）
- **旧分支 doDecideCalModeLegacy**（未配置 actTypeFlagConfigMap）：保持旧『实验命中→三标同时置 true』
- resolveExperiment 细分六类失败原因（未配置实验/参数key缺失/实验版本映射缺失/实验查询失败或未命中/实验组未映射计算模式/计算模式未映射版本）；实验查询异常仅影响该活动，queryExperimentGroup catch Throwable 返回 failureGroup（新规则 null 保留故障语义不误用组0）；版本统一写 model.setTargetCalVersion

**旧行为（Legacy 分支，快照 43de5317c 时期描述，保留供对照）**——配置缺失（实验名映射/场景计算模式映射/计算方法映射任一为空）→ 整体不分流，走默认；命中实验时三个开关同时置 true：calWithTargetVersion（用实验选出的版本计算）、needValidNewUser（触发新人标校验）、needQueryAlgorithmRechargeInfo（向激励/礼品卡侧追加查询算法档位）。

> **回答 BRD 时不能再断言『命中实验必查新人标』**——三标现已是每活动独立配置项而非固定副作用。

**实验选了算法版本但仍回退默认的兜底**（`checkNeedUseDefaultVersion`，语义 2026-11 未变）：

- 非算法场景（needQueryAlgorithmRechargeInfo≠true）→ 不回退
- 活动属于"新人活动/加榜活动"（`NEED_USE_DEFAULT_CAL_MODE_SCENE=[4,5]`）→ 强制回退默认版本
- 活动实际不含算法档位（`getAlgorithmPrice` 为空）→ 回退默认版本

即：**试金石实验决定"想用哪个版本"，但运行时若活动无算法档位或属新人/加榜场景，会被强制拉回默认固定版本**。注意：E卡即买即用被 overrideVersionForEcardJmjy 强制 V20 发生在该回退判定之后，**该回退对 E卡即买即用场景失效**。

[core:代码分析 CommonRechargeInfoServiceImpl.java#3258-3338；2026-11 重写 #3470-3669]

---

## 充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）

> 购物卡充值活动查询完成后，触发一次风控判断，命中风控则**抹掉本次返回的所有卡所有档位的赠品信息**（赠金置 0、清空赠品、打风控标记）。2026-07 把此逻辑从老的购物卡充值查询策略（QueryGiftCardRechargeInfoStrategy）抽出为公共 helper；**2026-11 重构为编排器三段式**，老策略的 checkAndPromotionRechargeInfoList 方法已整体删除，调用点改为 start/complete/cancel 编排。风控抹赠金的完整机制详见 shop-display 域 §17.4。

**编排器三段式（2026-11）** [core:代码分析 2026-11 RechargeRiskHelper.java:82-180,294-366; QueryGiftCardRechargeInfoStrategy.java:369-390]：

- **startRiskControl**（活动查询前判定模式）：escape 标记 RECHARGE_INFO_ESCAPE_RISK_CONTROL **最高优先跳过** > 全局开关 isQueryCSKPromotionRiskSwitch > 并行判定——请求 ext 功能标 RECHARGE_INFO_PARALLEL_RISK_CONTROL 或 DUCC queryRechargeInfoParallelRiskSwitch **任一开启即并行**；并行模式只用请求级+开卡信息构参不依赖活动结果，提交异常 fail-open 转跳过
- **completeRiskControl**（查询完成后汇合）：并行模式 future.get 依赖 RPC 自身超时；串行模式用活动结果补 price/riskScene/sceneTag 后调用
- **cancelRiskControl**（活动查询异常时取消任务），QueryGiftCardRechargeInfoStrategy 查询异常时取消后 rethrow
- checkAndEraseGift 保留为串行兼容入口（vendor 链路 QueryGiftCardRechargeInfoByVendorStrategy#176 仍用）
- 推荐链路：场景配置 parallelRechargeRiskControl=true 时向活动查询 extMap 透传并行风控功能标（默认 false，只决定功能标透传不覆盖 escape 最高优先级）

**2026-11 变化的语义细节**：

- riskScene 优先从 queryParam.activityType **正向推导**，缺失才走 (position,cardType) 反向索引（旧代码只有反向）
- 风控参数 sceneTag key 改用 ExpKeyConstants.SCENE_TAG
- eraseGiftAll **空档位活动也打 RISK_MARK**（旧代码首档 rechargeAmount 为 null 的活动跳过抹除标记）
- 抹除触发判定不变：仅当风控 RPC 明确返回不通过（data==FALSE）才抹赠金；data==null（风控语义不明）保守视为通过、**不抹**。异常兜底 catch(Throwable) 异常时不抹除（风控不可用≠风控失败）

[core:代码分析 RechargeRiskHelper.java; 2026-11 编排器化 #82-180,294-366; QueryGiftCardRechargeInfoStrategy.java#369-390 旧 checkAndPromotionRechargeInfoList 已删除]

## 月卡计次接入推荐链路（2026-11，细节归 meal-card 域）

> 月卡代我充次数分配改**背包式** + 充值并使用次数改**净差额口径**。本域只记推荐链路可见行为，完整机制（灰度双锁/门店×波次×地址归堆）见 knowledge/core/meal-card.md。

- 分配：usageByMid 按赠金抵扣降序逐 mid 装入，动态门槛 need>余额余量+充值余量则该 mid 跳过（后续更小 mid 仍可能装下），整卡互斥（need≤余额余量进余额集否则进充值集），消耗顺序严格先扣余额再扣充值；余额足够判定 availableBalance≥totalCount
- 充值并使用次数 = **净差额 max(0, 选中卡总消耗 unit − 账户可用余额)**，不取候选态总数（背包淘汰后偏大）；unUsed/unUsedRecommend 按 fillUnUsedMonthlyCardInfo 同一消耗顺序统一回填
- 入参地基（漏检补充）：商品维度新增店铺一级类目(storeCategoryLevel1Id)/配送地址/店铺地址(四级行政区+经纬度)转换透传（GiftCardQueryServiceImpl:293-325, OrderProductInfoDTO:58-70），是『门店×波次×地址』计次的输入侧链路 [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:2944-3090; RechargeHelper.java:1999-2090; MonthlyCardUsageCalculator.java:29-80]

## 2026-11 同步漏检补充（核查员发现）

- **超市卡订单扩展 ruleType 纠正**：超市卡(subType=1081)订单扩展信息的 ruleType 强制纠正为 1(HONGBAO_TYPE)，不论原 prizeType/type——保证礼品卡侧订单扩展信息 ruleType=1 [core:代码分析 2026-11 GiftCardQueryServiceImpl.java:653-657]
- **大促E卡查询类型**：GiftQueryTypeEnum 新增查询类型 9(所有可用大促E卡)/-9(所有不可用大促E卡)——『大促E卡』查询能力现状已存在 [core:代码分析 2026-11 GiftQueryTypeEnum.java:27-30]
- **模拟勾选汇总扩展**：SelectVirtualCardService 模拟勾选按卡类型汇总新增赠金子资产/赠金子卡抵扣金额两字段(giftSubAssetDiscountAmount/giftSubCardDiscountAmount)，并把各策略结果 extMap 合并进总结果 [core:代码分析 2026-11 SelectVirtualCardService.java:157-184]
- **useVirtualCards 入参收紧**：非null 收紧为非空集合（空列表原可通过、现被拒）；新增『混合结算用卡』业务日志场景标签 [core:代码分析 2026-11 UseVirtualCardService.java:44]
- **周期频次标签键与编码口径**：MetaData 周期频次标签键 uservo.frequency.tag.key（默认 2241935）；且 1.5.28-jmjy2 起 **frequencyPeriod 编码值直接等于天数（值域 3/7/15/30/60）**，V20 按 tag value『天数;次数』字面对齐解析——影响 crowd 频次规则的口径 [core:代码分析 2026-11 MetaData.java:560-568]

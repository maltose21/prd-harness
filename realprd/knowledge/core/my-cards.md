# Core 知识：我的卡列表/查询

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-12-08（代码快照 872c5a57a6a189fc1af74974635ebdd4bd82347e，2026-11-18；本次应用详见 docs/knowledge-updates/2026-12-07/realprd-applied.md）

> 说明：本模块覆盖"我京/我的"场景下购物卡（礼品卡）资产的三类查询能力——汇总、列表分页、按卡查详情。底层资产由三个来源聚合：**本金（礼品卡）+ 赠金（红包）+ 膨胀金（PZJ）**，三者通过线程池并行查询、按规则合并。

---

## 一、JSF 对外接口层

接口类：`MyVirtualCardService`（export 包）；实现类：`MyVirtualCardServiceImpl`（`@Service("myVirtualCardServiceImpl")`）

| 方法 | 入参 | 出参 | 用途 | 溯源 |
|------|------|------|------|------|
| queryVirtualCardBaseInfo | PropertyQueryGroupParam | Result<List<PropertyGroupVO>> | 卡汇总（各类型数量+总余额） | [core:代码分析 MyVirtualCardServiceImpl.java 95-108] |
| queryVirtualCardForPage | PropertyQueryListParam | PageResult<PropertyVO> | 卡列表分页 | [core:代码分析 MyVirtualCardServiceImpl.java 115-128] |
| queryPropertyDetailById | PropertyDetailQueryParam | Result<PropertyDetailResultVO> | 按卡查详情（余额+交易流水+扩展信息） | [core:代码分析 MyVirtualCardServiceImpl.java 154-165] |
| queryPropertyHistoryListForPage | PropertyQueryListParam | PageResult<PropertyVO> | 历史卡列表分页 | [core:代码分析 MyVirtualCardServiceImpl.java 172-183] |
| queryVirtualCardRechargeInfo | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 查充值档位（非本模块核心） | [core:代码分析 MyVirtualCardServiceImpl.java 136-147] |
| queryCardBalanceByVendor | VendorCardBalanceQueryParam | Result<List<PropertyVO>> | 按商家 ID 批量查卡余额（商家维度聚合，2026-07 新增） | [core:代码分析 MyVirtualCardServiceImpl.java 快照43de5317c] |
| queryRechargeInfoByVendor | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 按商家 ID 批量查充值活动+档位（2026-07 新增） | [core:代码分析 MyVirtualCardServiceImpl.java 快照43de5317c] |
| submitRecharge / applyTransferRecharge / queryRechargeOrder / queryRechargeOrderForType / queryUserAgreement / signAgreement | — | — | 充值/转充/协议（非本模块核心） | [core:代码分析 MyVirtualCardServiceImpl.java 186-260] |

> 按商家 ID（vendorId）批量查询是 2026-07 新增能力，主体逻辑（余额聚合三步 + 充值活动推荐选优 + 风控抹赠金）记于 shop-display 域 §17。本域仅登记其对外接口入口。

> 2026-11 出参 RechargeInfoVo 新增 touchstoneParamValue 字段（所属活动试金石实验标签值，旧活动允许为空），影响上表 queryVirtualCardRechargeInfo / queryRechargeInfoByVendor 两接口出参契约；字段级契约详见 shop-display §17 / recharge 域。[core:代码分析 2026-11 RechargeInfoVo.java 152-180 快照d64d594a]

**接口统一异常兜底**：每个方法体均为 try-catch 包裹，调用对应 ApiProcessService 的 `execute()`，正常返回结果并 `setUniformBizInfo`；异常时返回 `SYSTEM_EXCEPTION` 结果码、不抛出（保证查询接口不因单点异常崩溃）。[core:代码分析 MyVirtualCardServiceImpl.java 99-107, 119-126, 157-164]

---

## 二、策略路由机制

### 2.1 ApiProcessService → Strategy 两级路由

四个查询入口均继承 `AbstractApiProcessService`/`AbstractApiPageProcessService`，路由模式一致：

1. `checkParam(param)` 基础校验
2. 由**卡类型** `PropertyTypeEnum.getByType(type)` + **方法名** `getMethodName()` 经 `PropertyStrategyHelper.getStrategyName(propertyTypeEnum, methodName)` 计算出策略名
3. `checkStrategy(strategyName)`：策略不可用 → 直接返回 `SYSTEM_DEGRADATION` 且 `finish=true`（降级当成功）
4. `strategyMap.get(strategyName)` 取策略实例并 `strategy.execute(param)`
5. `strategyResult.isSuccess()` → 取 data、`finish=true`；否则 `finish=false`、`code=FAIL`、拼接 errMsg

[core:代码分析 QueryVirtualCardForPageService.java 44-80] [core:代码分析 QueryVirtualCardBaseInfoService.java 36-73] [core:代码分析 QueryVirtualCardDetailByIdService.java 36-74]

> 2026-11 查询路由基类 AbstractApiService 新增统一业务日志钩子 doBizLog（DongLogger，execute 成功路径调用，默认空实现），现状具备统一业务日志埋点扩展点，不改变查询路由与降级行为。[core:代码分析 2026-11 AbstractApiService.java 35-36, 74, 104-113 快照d64d594a]

### 2.2 方法名常量与策略映射

| API Service | getMethodName() 常量 | 路由到策略类 | 卡类型校验 | 溯源 |
|------|------|------|------|------|
| QueryVirtualCardBaseInfoService | API_METHOD_QUERY_BASE_INFO_VIRTUAL_CARD | QueryGiftCardBaseInfoStrategy | type==3（仅购物卡） | [core:代码分析 QueryVirtualCardBaseInfoService.java 75-78] |
| QueryVirtualCardForPageService | API_METHOD_QUERY_PAGE_VIRTUAL_CARD | QueryGiftCardForPageStrategy | type==3 | [core:代码分析 QueryVirtualCardForPageService.java 82-85] |
| QueryVirtualCardDetailByIdService | API_METHOD_QUERY_BASE_INFO_VIRTUAL_CARD_BY_ID | QueryGiftCardBaseInfoByIdStrategy | type∈{3,2} | [core:代码分析 QueryVirtualCardDetailByIdService.java 76-79] |
| QueryAllVirtualCardsBySkusService | GIFT_STRATEGY_QUERY_ALL_CARDS_BY_SKU | QueryAllCardsBySkusStrategy（gift 包） | strategyName 用 `Constants.GIFT_CARD` 固定卡类型 | [core:代码分析 QueryAllVirtualCardsBySkusService.java 38, 69-71] |

> 2026-11 该策略查红包（FUNCTION_MARK_GET_ALL_SUB_ASSET 场景）时的红包体系白名单配置项由 selectGiftCardHongBaoOrgStr 修正为 queryGiftCardHongBaoOrgStr（默认含超市卡 JD_CHAO_SHI），超市卡红包体系自此纳入按 SKU 查适用卡的赠金合并（bug 修复，非新能力）；配置项详情详见 shop-display.md §18。[core:代码分析 2026-11 QueryAllCardsBySkusStrategy.java 341-347 快照d64d594a]
>
> 同策略入参同期新增收货/门店地址透传（deliveryAddress/storeAddress，省市区镇四级 ID+经纬度），已具备把地址传给底层查卡的输入端能力，主归属 shop-display.md §18。[core:代码分析 2026-11 QueryAllCardsBySkusStrategy.java 447-460 快照d64d594a]

**PropertyTypeEnum 全枚举** `[core:代码分析 PropertyTypeEnum]`：JING_BEAN(type=1)、HONG_BAO(2)、SHOPPING_CARD(3)、MONTHLY_CARD(4)、E_CARD(5)。my-cards 查询链路只对 type=3（→giftCard）、type=2（→hongBao）有策略前缀；type=1/4/5 经 `getStrategyName` 返回 null（无对应查询策略）。

> **2026-12 按 SKU 查卡出参映射补充**：RPC DTO `CardQueryResultDTO` 新增 `Map<String,String> extMap`，防腐层从下游 `CardQueryResult` 拷贝，策略再 `putAll` 到 `CardQueryResultVo.extMap`。下游若带 `subMsg` 同 key 会覆盖先前写入值；具体 key 语义待下游契约另证。[core:代码分析 2026-12 CardQueryResultDTO.java:20、GiftCardQueryServiceImpl.java:127-134、QueryAllCardsBySkusStrategy.java:264-271，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

### 2.3 入口参数校验差异（checkParam）

- **汇总入口**：`PropertyQueryParamList` 非空且每项 `type` 必须 == 3；`QueryVirtualCardBaseInfoService` 额外要求 list size == 1。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 82-91] [core:代码分析 QueryVirtualCardBaseInfoService.java 29-34]
- **列表入口**：pin / propertyQueryParam / pageInfoParam / pageSize / type 均非空，type 必须 == 3。[core:代码分析 QueryGiftCardForPageStrategy.java 103-111]
- **详情入口**：见第四章「详情策略 checkParam 全枚举」。

---

## 三、汇总策略 QueryGiftCardBaseInfoStrategy（type=3 购物卡汇总）

### 3.1 总开关与降级

`degradation()` = `!metaData.isQueryShoppingCardSwitch()`（汇总总开关关闭则整体降级）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 369-371]

### 3.2 三源并行查询（线程池 jsfTaskExecutor，超时 1000ms）

`queryShoppingCardInfo` 提交三个 Future，各自 `get(1000, MILLISECONDS)`：[core:代码分析 QueryGiftCardBaseInfoStrategy.java 127-155]

> 线程池 `jsfTaskExecutor`（汇总/列表/详情并行查询共用）参数：core=32、max=256、queue=0、keepAlive=300s、拒绝策略 **CallerRunsPolicy**（队列 0，满则交主线程执行、不丢任务——高并发下并行退化为串行而非报错，是降级行为的隐藏前提）。[core:代码分析 spring-config-thread.xml · jsfTaskExecutor]

| 来源 | 查询方法 | RPC 调用 | 子开关 | 溯源 |
|------|------|------|------|------|
| 礼品卡数量金额 | getListResultDTO | myGiftCardServiceRpc.queryCardCountAndAmount | isQueryShoppingCardGiftSwitch | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 195-207] |
| 红包余额（超市赠金为主） | queryHongbaoBalance | myHongBaoBalanceServiceRpc.getUsableBalance | isQueryShoppingCardHongbaoSwitch | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 333-341] |
| 膨胀金数量金额 | queryExpansionCountAndAmount | myExpansionMoneyServiceRpc.queryExpansionMoneyAmountAndCount | isQueryShoppingCardExpansionSwitch | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 343-353] |

子开关关闭时对应来源返回 `SYSTEM_DEGRADATION`（不真正调用 RPC）。膨胀金还需 `checkPzjQuery(param)==true` 才查，否则返回 SUCCESS 空。红包入参固定 `setBlockMonthlyCardHongBao(true)`（屏蔽月卡红包）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 321-327, 347-348]

### 3.3 汇总数量/金额合并规则（buildPropertyWithResults）

[core:代码分析 QueryGiftCardBaseInfoStrategy.java 216-265]

- **礼品卡**：`amount` 累加各 CardCountAndAmountDTO.amount；`count` 累加 count；若卡类型 == 1081（超市卡）则标记 `isHaveSuperMarketCard=true`；每个卡类型生成一条 `PropertyGroupBySubTypeVo(cardType, amount)`。
- **红包**：若**无**超市卡，`count + 1`（红包整体算一张）；`amount` 累加红包总额；按 org 维度把红包余额加到对应 subType 的 PropertyGroupBySubTypeVo.balance 上。
- **膨胀金**：`count + availWalNum`；`amount + (payAmount + freeAmount)`；生成 `EXPANSION_CASH` 子类型条目。
- 方法注释明确：「有礼品卡有红包数量算 1，余额累加；有其中一个数量算 1，没有则数量为 0」。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 120-126]

### 3.4 聚合卡合并（mergePropertyForGroup）

按 `needGroupCardTypeList` 把底层子类型的 balance 合并到聚合卡类型下（`metaData.getCardTypeGroupMap()` 反查归属），删除被合并的子项，最后还原入参 subType。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 165-192]

### 3.5 关键常量

| 常量 | 值 | 含义 | 溯源 |
|------|------|------|------|
| SHOPPING_CARD_TYPE | 3 | 购物卡类型 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 74] |
| GITF_CARD_TYPE_FOR_SUPERMARKET | "1081" | 超市卡（红包体系 JD_CHAO_SHI） | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 68, 71] |
| GITF_CARD_TYPE_FOR_FASHION | "1082" | 时尚卡（Fashion_Card） | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 69, 72] |
| GITF_CARD_TYPE_FOR_MEAL | "1084" | 外卖/饭卡（Takeout_Card） | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 70, 73] |
| QUERY_ITEM_GIFT_CARD | 2 | 查询项=礼品卡 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 75] |
| EXPANSION_SOURCE_CODE | "BENEFITCENTER" | 膨胀金来源=权益中心 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 76] |
| THREAD_TIMEOUT | 1000 | 并行查询超时(ms) | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 78] |

> 2026-11 Constants 新增常量中与查询/展示相关的主归属 shop-display（如 OPEN_XCARD_FLOOR 商详 XCard 独立楼层标）与推荐/充值域（UP_PRICE_TYPE 上浮档位类型、CROWD_POOL_* 人群平台常量等），详见对应域 Core 文档，本域查询链路无新增常量。[core:代码分析 2026-11 Constants.java 256-302, 355-361 快照d64d594a]

---

## 四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）

`degradation()` = `!metaData.isQueryShoppingCardGiftSwitch()`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 185-187]

### 4.1 checkParam 全枚举（强校验）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 98-133]

1. param / pin / queryPropertyDetailParam 非空。
2. `type` 必须为 3 或 2。
3. `checkQueryItem`：queryItemList 长度 1~3，且全部为有效 QueryItemTypeEnum（非 UNKNOWN）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1430-1440]
4. `idSubTypeMap` 非空时：size ≤ `metaData.getGiftCardMaxQuerySize()`；每个 (mid, subType) 须通过 `SubPropertyTypeEnum.checkMidAndSubType` 校验匹配。
5. id / idSubTypeMap / vendorId / vendorIdSubTypeMap **不可全为空**，否则抛 IllegalArgumentException。
6. `vendorIdSubTypeMap` 非空时：所有 subType 必须等于 `SubPropertyTypeEnum.MEAL_BRAND_CARD.getSubTypeId()`（品牌饭卡）。⚠️ 代码注释存在不一致：117 行注释写"1084指的是外卖卡"、121 行异常文案写"only support subType 1089"，但实际校验值取自 `MEAL_BRAND_CARD` 枚举——具体数值以枚举为准，注释数值不可信。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 117-123]
7. `vendorId` 非空时：subTypeList size==1 且为 MEAL_BRAND_CARD。
8. queryItemList 含 `BALANCE_COMPONENT` 时：subType 必须在 `RechargeActivityTypeEnum.BALANCE_TRANSFER_TYPE_SET`（支持转赠）或为 `GROUP_MEAL_CARD`，否则报"该卡类型不存在转赠场景"。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 128-132]

### 4.2 doBusiness 分流

- 仅处理 `type==SHOPPING_CARD_TYPE(3)`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 144]
- 时尚卡兼容：subTypeList 为空时默认补 `FASHINON_CARD`（标注 todo 待前端改造后删除）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 145-148]
- 进入 `queryShoppingCardInfoById`，再按入参形态二选一：[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 196-217]
  - `idSubTypeMap` 或 `vendorIdSubTypeMap` 非空 → **批量异步** `queryShoppingCardInfoByIdListAsync`
  - 否则 → **单卡** 串行：queryBalanceById + queryTransactionRecordsById + queryExpInfoById

### 4.3 批量异步查询 queryShoppingCardInfoByIdListAsync

进入批量分支后，若 queryItems **不含 BALANCE**，则立即返回 SUCCESS 空结果（result.finish=true、code=SUCCESS，不发起查询）；**含 BALANCE 才**发起三个并行 Future（各 1 秒超时，异常仅记日志不阻断）：[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 283-303, 341-349]

| 来源 | RPC | 溯源 |
|------|------|------|
| 膨胀金（按 activityId） | myExpansionMoneyServiceRpc.queryExpansionMoneyAmountInfoById | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1510-1543] |
| 礼品卡余额（按 memberIds） | myGiftCardServiceRpc.queryCardBalance | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 322-330] |
| 可用红包列表 | myHongBaoBalanceServiceRpc.getUsableHongBaoList | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 357-375] |

合并结果 `buildPropertyVOList`：礼品卡+红包成功才转 PropertyVO；膨胀金独立转换；只要（礼品卡&红包成功）或膨胀金成功即 finish=true，否则 SYSTEM_DEGRADATION。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 430-486]

### 4.4 单卡余额查询 queryBalanceById（本金 + 余额组成 + 赠金 聚合）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 539-594]

1. 触发条件：queryItems 含 BALANCE 或 JUST_BALANCE（决定 balanceMode）。
2. 查本金：`myGiftCardServiceRpc.queryCardDetailById`。
3. 查余额组成（转赠次数）：`queryBalanceComponent` → `tradeAccountServiceRpc.getBalanceComponent`，开关 `isQueryTradeBalanceComponent` 且 queryItems 含 BALANCE_COMPONENT 且卡有 giftcardId 才查；资产代码固定 `Constants.STORED_VALUE_FOOD_CARD`、账户号=giftcardId。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 219-242]
4. `filterCardNeedBalanceComponent`：卡类型支持查转赠次数且无子卡→主卡；有子卡只取一张（普通卡）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 688-702]
5. 查赠金：`queryHongBaoDetailById(BALANCE)` → `getUsableBalance`。
6. 本赠金聚合 `mergeGiftInfoToPrincipal`：按 orgFlag + memberId 把赠金明细绑到本金/子卡，累加 giveAmountTotal、acceptBonusBalance（收礼红包余额按 send_type=present 单独累计）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 621-662]
7. 本金 & 赠金均 SUCCESS 才置 SUCCESS，否则 SYSTEM_DEGRADATION。

### 4.5 单卡明细查询 queryTransactionRecordsById（本/赠金分查 + 混排游标）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 719-769]

- queryItems 含 TRANSACTION 才查。
- fundsTypeList 含 **本金**（PRINCINPAL_SHOPPING_CARD_TYPE）→ `queryCardDetailById` 查本金流水。
- fundsTypeList 含 **赠金**（CASH_GIFT_SHOPPING_CARD_TYPE）→ `queryHongBaoDetailById(TRANSACTION)` → `getHongBaoDetail`。
- **混排逻辑**：`mixTransactionWithIndex==true` 且 fundsTypeList.size > 1 时，本赠金流水合并后按 `transactionTime` 倒序（null 排最后）、`limit pageSize`，并维护双游标 `PageIndexVo{bjIndex, zjIndex}`（本金/赠金各自最后位置；未更新则沿用入参游标）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 757-789]
- 赠金流水转换时：按 bonus_send_type 映射 TransactionTypeEnum；GIFT_CARD_BONUS_CONSUME/REFUND 用 busId 作 orderId，否则用扩展字段；补充红包过期时间（二次调 getUsableHongBaoList 取 timeEnd）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 833-921]
- **红包明细操作类型字典 HONG_BAO_TRANSACTION_DICT**（RPC 层静态块，按 transactionType 归类）：充值类（RECHARGE_QUERY_TYPE）含 SEND/RECOVER/EXPIRE/DELAY/INVALID/CASH_OUT/CASH_OUT_ROLLBACK/RECOVER_ROLLBACK/CONSUME/CORRECT；消费类（CONSUME_QUERY_TYPE）含 USED/ROLLBACK/RETURN。[core:代码分析 MyHongBaoBalanceServiceRpcImpl 静态块 HONG_BAO_TRANSACTION_DICT]

### 4.6 单卡扩展信息 queryExpInfoById

queryItems 含 EXP_INFO 才查；`queryCardDetailById(EXP_INFO)` 取卡底图、品牌等扩展 Map。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1065-1081]

### 4.7 单卡结果码聚合 buildResultWithData

任一来源 isFinish → finish=true；三者全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；任一 SYSTEM_DEGRADATION→SUCCESS（降级当成功）；默认 INCOMPLETE。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 497-530]

### 4.8 聚合卡红包 memberId 解析

- 品牌饭卡聚合卡（MEAL_BRAND_CARD）：调 `myGiftCardServiceRpc.queryMemberAndVendorMapping` 查开卡信息，取子项 memberId 列表。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 954-994]
- 红包明细当前仅支持查单个体系，聚合卡子项只取其中一个（代码注明"未来需支持多个时再改造"）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 984-991, 996-1010]

---

## 五、列表分页策略 QueryGiftCardForPageStrategy（type=3）

`degradation()` = `!metaData.isQueryShoppingCardListSwitch()`。[core:代码分析 QueryGiftCardForPageStrategy.java 995-997]

### 5.1 主流程（doBusiness）

[core:代码分析 QueryGiftCardForPageStrategy.java 120-166]

1. `getNeedGroupCardTypeList` 取需聚合卡类型；`spiltGroupCardParam` 把聚合卡类型拆成底层子类型。
2. `queryUsableHongBaoList`（同步）查可用红包列表。
3. **并行**（线程池，1000ms 超时）：`queryGiftCardList`（传入红包的 memberId 列表）+ `queryExpansionList`。
4. `buildPropertyVOList`：礼品卡 + 膨胀金分别转 PropertyVO。
5. `buildResultExtMap`：膨胀金 activityIds / memberIds 与入参去重，返回重复 id 集合。
6. `sortPropertiesByRecentTime`：按最近时间倒序。
7. `topGiftCard`：置顶。
8. `memoryPage`：内存分页。
9. `updatePageResultStatus`：结果码聚合；`totalCount` = 排序后总条数。

### 5.2 礼品卡列表查询 queryGiftCardList

- 开关 `isQueryShoppingCardGiftSwitch` 关 → SYSTEM_DEGRADATION。
- `buildCardListInfoParam`：**默认查 50 条、pageNo 写死 1**（底层只取第一页，分页在内存做）；subTypeList = `getSubTypeList(..., giftCardSupportCardList)`；传入红包 memberIds。[core:代码分析 QueryGiftCardForPageStrategy.java 338-352, 955-966]
- subTypeList 空 → 返回 SUCCESS 空。
- RPC：`myGiftCardServiceRpc.queryGiftCardList`。

### 5.3 膨胀金列表查询 queryExpansionList

[core:代码分析 QueryGiftCardForPageStrategy.java 285-320]

- 开关 `isQueryShoppingCardExpansionSwitch` 关 → SYSTEM_DEGRADATION；`checkPzjQuery==false` → SUCCESS 空。
- 入参固定 `source=BENEFITCENTER`、`tab=normal`（生效中）；支持 `expansionTopId` 置顶活动。
- RPC：`myExpansionMoneyServiceRpc.queryExpansionMoneyList`。
- 转 PropertyVO（createPropertyVO）：金额**分→元**用 `divide(100, 2, HALF_DOWN)`；`balance = payAmount + freeAmount`，`subBalance = freeAmount`；按钮 `BTN_USE`→exchangeUrl、`BTN_RECHARGE`→rechargeUrl；resource = EXPANSION。[core:代码分析 QueryGiftCardForPageStrategy.java 533-579, 619-631]

### 5.4 排序规则 sortPropertiesByRecentTime

取每个 PropertyVO 所有子属性（含子卡 propertyVoGroupList）的 `lastUpdateTime` 最近值（`DateUtils.selectRecently`），按 `date2.compareTo(date1)` **倒序**（新→旧）；无时间者排最后。[core:代码分析 QueryGiftCardForPageStrategy.java 185-226]

### 5.5 置顶规则 topGiftCard

两种置顶（互斥判断、各自独立 if）：[core:代码分析 QueryGiftCardForPageStrategy.java 387-418]
- `ShopCradTopIdEnum.EXPANSION`（expansionTopId）：匹配 PropertyVO.activityId 移到列表首位。
- `ShopCradTopIdEnum.TOP_MID`（topMemberId）：匹配 memberId 移到首位。
- 命中的置顶 id 同时回写 resultExtMap。

### 5.6 内存分页 memoryPage

入参 extMap 含 `queryAllCard==1`（QUERY_ALL_CARD_MARK / CONFIRM_NUM_1）→ 不分页，返回全量；否则 `PageUtils.paginate(list, pageNo, pageSize)` 内存切片（默认 pageNo=1, pageSize=10）。[core:代码分析 QueryGiftCardForPageStrategy.java 228-236, 449-457]

### 5.7 列表结果码聚合 updatePageResultStatus

任一来源 isFinish → finish=true；三者全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；任一 SYSTEM_DEGRADATION→SUCCESS（降级当成功）。[core:代码分析 QueryGiftCardForPageStrategy.java 245-272]

### 5.8 聚合卡合并 convertCardDTO2PropertyVO

[core:代码分析 QueryGiftCardForPageStrategy.java 678-748]

- 卡按 memberID 分组（每个 mid 一张卡）、红包按 memberId 分组。
- 需按类聚合（needGroupCardTypeList 命中）→ `mergePropertyForCardType`（key=聚合卡类型）。
- 携带 GroupCardInfoDTO.id 的 → `mergePropertyForId`（key=聚合 id）。
- **无 memberID 的卡**：记 error 日志、单独处理且不返回赠金。[core:代码分析 QueryGiftCardForPageStrategy.java 715-739]
- `fillSubPropertyDetails`：余额 = 本金 + 赠金（balance、subBalance 均累加红包 accountBalance），并追加本金"自有明细"项（FUND_TYPE_PRINCIPAL）。[core:代码分析 QueryGiftCardForPageStrategy.java 876-909]

### 5.9 关键常量

| 常量 | 值 | 含义 | 溯源 |
|------|------|------|------|
| SUB_GIFT_CARD_TYPE_CSK | "1081" | 超市卡子类型 | [core:代码分析 QueryGiftCardForPageStrategy.java 63] |
| FUND_TYPE_PRINCIPAL / FUND_TYPE_BONUS | 1 / 2 | 资金类型 本金/赠金 | [core:代码分析 QueryGiftCardForPageStrategy.java 65-66] |
| NORMAL | "normal" | 膨胀金资产状态=生效中 | [core:代码分析 QueryGiftCardForPageStrategy.java 67] |
| QUERY_ALL_CARD_MARK / CONFIRM_NUM_1 | "queryAllCard" / "1" | 不分页标记 | [core:代码分析 QueryGiftCardForPageStrategy.java 76, 81] |
| 礼品卡底层查询条数 | 50 | 写死查第一页 50 条 | [core:代码分析 QueryGiftCardForPageStrategy.java 960-962] |

---

## 六、旧卡转移结果查询（轮询，含状态机）

类：`GiftCardStorageQueryServiceRpcImpl`（用于充值转移/退卡转移场景查询转移结果）

`queryCardTransferResult(CardRefundParamDTO)`：[core:代码分析 GiftCardStorageQueryServiceRpcImpl.java 38-57]
- **轮询**：`while (System.currentTimeMillis() - startTime < 1000)` 内反复调 `storageRefundService.queryStorageRefundList`。
- **终态**：`storageRefundTask.getStatus() == 6` 时 break（转移完成）。
- 成功且 task 非空 → SUCCESS 返回 CardRefundResultDTO；否则 FAIL。
- 基础参数：securityKey/systemName/channel 取自 `GiftCardPurchaseServiceRpcImpl` 静态常量，userIp 透传、serverIp 取本机。[core:代码分析 GiftCardStorageQueryServiceRpcImpl.java 72-89]
- 出参字段：pin、thirdOrderId(requestId)、refundAmount、realRefundAmount、newOrderNeedPayAmount、newOrderRealPayAmount、newOrderId。[core:代码分析 GiftCardStorageQueryServiceRpcImpl.java 59-70]

---

## 七、RPC 依赖汇总

| RPC 接口 | 方法 | 用途 | 调用方 | 同步/异步 |
|------|------|------|------|------|
| IMyGiftCardServiceRpc | queryCardCountAndAmount | 礼品卡数量金额（汇总） | BaseInfoStrategy | 线程池并行 |
| IMyGiftCardServiceRpc | queryGiftCardList | 礼品卡列表 | ForPageStrategy | 线程池并行 |
| IMyGiftCardServiceRpc | queryCardBalance | 批量卡余额 | ByIdStrategy(批量) | 线程池并行 |
| IMyGiftCardServiceRpc | queryCardDetailById | 单卡本金余额/明细/扩展 | ByIdStrategy(单卡) | 串行 |
| IMyGiftCardServiceRpc | queryMemberAndVendorMapping | 品牌饭卡开卡信息 | ByIdStrategy | 串行 |
| IMyHongBaoBalanceServiceRpc | getUsableBalance | 红包可用余额 | BaseInfo / ById | 并行/串行 |
| IMyHongBaoBalanceServiceRpc | getUsableHongBaoList | 可用红包列表 | ForPage / ById | 同步/并行 |
| IMyHongBaoBalanceServiceRpc | getHongBaoDetail | 红包流水明细 | ByIdStrategy | 串行 |
| IMyExpansionMoneyServiceRpc | queryExpansionMoneyAmountAndCount | 膨胀金数量金额 | BaseInfoStrategy | 线程池并行 |
| IMyExpansionMoneyServiceRpc | queryExpansionMoneyList | 膨胀金列表 | ForPageStrategy | 线程池并行 |
| IMyExpansionMoneyServiceRpc | queryExpansionMoneyAmountInfoById | 膨胀金按 activityId 查 | ByIdStrategy(批量) | 线程池并行 |
| ITradeAccountServiceRpc | getBalanceComponent | 余额组成（转赠次数） | ByIdStrategy | 串行 |
| IGiftCardStorageQueryServiceRpc | queryCardTransferResult | 旧卡转移结果 | 转移/退卡场景 | 轮询(≤1s) |

外部体系标识（红包系统）：`JD_CHAO_SHI`（超市卡）、`Fashion_Card`（时尚卡）、`Takeout_Card`（外卖卡）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 66-70]

---

## 八、配置开关（metaData / DUCC）

| 开关方法 | 作用域 | 关闭时行为 | 溯源 |
|------|------|------|------|
| isQueryShoppingCardSwitch | 汇总总开关 | 汇总策略整体 degradation | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 370] |
| isQueryShoppingCardListSwitch | 列表总开关 | 列表策略整体 degradation | [core:代码分析 QueryGiftCardForPageStrategy.java 996] |
| isQueryShoppingCardGiftSwitch | 礼品卡（本金）查询 | 详情策略 degradation；列表/汇总该来源 SYSTEM_DEGRADATION | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 186] [core:代码分析 QueryGiftCardForPageStrategy.java 340] [core:代码分析 QueryGiftCardBaseInfoStrategy.java 197] |
| isQueryShoppingCardHongbaoSwitch | 红包（赠金）查询 | 对应来源 SYSTEM_DEGRADATION | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 334] [core:代码分析 QueryGiftCardForPageStrategy.java 328] |
| isQueryShoppingCardExpansionSwitch | 膨胀金查询 | 对应来源 SYSTEM_DEGRADATION | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 344] [core:代码分析 QueryGiftCardForPageStrategy.java 287] |
| isQueryTradeBalanceComponent | 余额组成（转赠次数） | 不查记账簿 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 224] |
| isMidBuildSwitch | vendorId 拼 mid 兼容逻辑 | 不做 mid 构建/赠金筛选 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 370, 1358] |
| getGiftCardMaxQuerySize | 批量查询上限 | checkParam 校验 idSubTypeMap size | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 108] |
| getGiftCardSupportCardList | 支持卡类型列表 | 决定 subTypeList | [core:代码分析 QueryGiftCardForPageStrategy.java 963] |
| getShoppingCardHongbaoOrgList | 红包体系白名单 | `getHongbaoOrgList` 由 subType 映射 hongbaoOrg 后，还须命中此白名单才纳入红包查询 | [core:代码分析 AbstractCommonStrategy · getHongbaoOrgList] |
| getCardTypeGroupMap / getCardTypeGroupConfig | 聚合卡配置 | 聚合卡拆分/合并 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 174] [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 559] |
| checkNeedQueryBalanceComponent(subType) | 卡类型是否支持查转赠次数 | 过滤需查余额组成的卡 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 690, 699] |

> 2026-11 新增查询类配置 isQueryRechargeInfoParallelRiskSwitch：充值活动查询并行风控总开关，默认关。同期其余新配置（E卡即买即用上浮多选开关 ecardJmjyUpliftMultiselectEnable、月卡按门店×波次×地址计次灰度 monthlyUsageStoreWaveAddrCalcConfig、用户周期频次 tag key frequencyTagKey）主归属充值/推荐与月卡域，不在本域展开。[core:代码分析 2026-11 MetaData.java 236-241, 269-281, 531-547 快照d64d594a]

---

## 九、核心枚举

### 9.1 ResultCodeEnum（结果码，决定降级/聚合）
SUCCESS、FAIL、INCOMPLETE、SYSTEM_EXCEPTION、SYSTEM_DEGRADATION。
聚合规则一致（三处通用）：任一 isFinish→finish=true；全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；**任一 SYSTEM_DEGRADATION→SUCCESS（降级视为成功）**；默认 INCOMPLETE。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 274-300]

### 9.2 QueryItemTypeEnum（查询项，详情入口用）
BALANCE（本+赠余额）、JUST_BALANCE（仅本金余额）、TRANSACTION（流水）、EXP_INFO（扩展信息：卡底图/品牌）、BALANCE_COMPONENT（余额组成/转赠次数）、BALANCE_EXPIRE_INFO（过期信息）、UNKNOWN。校验时最多 3 项。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 105, 128, 224, 289, 541, 725, 1067, 1340, 1430-1440]

### 9.3 FundsTypeEnum（资金类型）
PRINCINPAL_SHOPPING_CARD_TYPE（本金，type=1）、CASH_GIFT_SHOPPING_CARD_TYPE（赠金/红包，type=2）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 732, 747, 889]

### 9.4 CardResourceEnum（资产来源，决定 uuid 前缀）
LPK（礼品卡/本金）、EXPANSION（膨胀金）。uuid = `resource + "_" + id`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 474, 526, 1188]

### 9.5 SubPropertyTypeEnum（子资产/卡品类）
关键字段：subTypeId、hongbaoOrg（红包体系）、hongbaoOrgFlag、bizType（业务类型）。已知项：MARKET_CARD、FASHINON_CARD（时尚卡）、MEAL_BRAND_CARD（品牌饭卡）、GROUP_MEAL_CARD、EXPANSION_CASH（膨胀金现金）。vendorId 拼 memberId 规则 = `bizType + "-" + vendorId`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 89-93, 119, 255-262, 311, 1539]

**全枚举**（字段：subTypeId, name, hongbaoOrg, bizType, cardType）[core:代码分析 SubPropertyTypeEnum]：

| subTypeId | name | hongbaoOrg | bizType | cardType |
|-----------|------|-----------|---------|----------|
| 1080 | 储值卡不含超市卡 | null | null | -1 |
| 1081 | 超市卡 | JD_CHAO_SHI | 7 | 1 |
| 1082 | 时尚卡 | Fashion_Card | 9 | 2 |
| 1083 | 超市卡册 | null | null | -1 |
| 1084 | 外卖卡 | Takeout_Card | 10 | 1 |
| 1085 | 健康卡 | Health_Card | 11 | 1 |
| 1086 | 家装卡 | Decoration_Card | 12 | 1 |
| 1087 | 图书卡 | Book_Card | 13 | 1 |
| 1088 | 健康品牌卡 | Brand_Health_Card | 14 | 2 |
| 1089 | 外卖品牌卡 | Takeout_Brand_Card | 15 | 2 |
| 1090 | 员工饭卡 | null | 17 | 1 |
| 1091 | 企业B饭卡 | null | 18 | 1 |
| PZJ | 膨胀金 | null | null | -1 |
| CZJ | 储值金 | null | null | -1 |
| GWK | 购物卡 | null | null | -1 |
| GROUP_MEAL | 聚合卡-饭卡 | null | 0 | 1 |
| GROUP_BRAND_MEAL | 聚合卡-饭卡 | null | 0 | 2 |
| 3 | E卡 | null | null | 1（isGiftCard=true） |

- 超市卡赠金无 subType 且 orgFlag==JD_CHAO_SHI_ORG_FLAG（"0000000000000001"）时，补固定 memberId = `7-9999900001`（`Constants.CSK_MEMBER_ID`）。[core:代码分析 MyHongBaoBalanceServiceRpcImpl · CSK_MEMBER_ID]

### 9.6 ShopCradTopIdEnum（置顶类型）
EXPANSION（膨胀金置顶 id）、TOP_MID（按 memberId 置顶）。[core:代码分析 QueryGiftCardForPageStrategy.java 394, 406]

---

## 十、核心数据模型（出参 VO）

### 10.1 PropertyGroupVO（汇总出参）
amount（总金额）、count（总数量）、subType、propertyGroupBySubType（Map<subType, PropertyGroupBySubTypeVo{subType, balance}>）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 146-153, 230-264]

### 10.2 PropertyVO（列表/详情出参，关键字段）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1133-1216]
- 标识：id、memberId、pin、key、typeId(=3)、subTypeId、subTypeName、uuid、activityId、vendorId、cardBrandId、ruleId/ruleName
- 金额：principalBalance（本金）、subBalance（赠金）、balance（= 本金 + 赠金）、acceptBonusBalance（收礼红包）、acceptPrincipalBalance、usedGiftAmount/unUsedGiftAmount/nonRefundableGiftAmount
- 退款：canRefundAmount、canNotRefundAmount、canRefundFeeAmount、canNotRefundFeeAmount、refundReasonCode
- 展示：state、ableDesc/disableDesc、showIcon、showStyle、logoUrl、brandPicUrl、exchangeUrl、rechargeUrl、propertyDetailsUrl、subPropertyListUrl
- 明细/子结构：subPropertyDetailVOList（按过期时间排序、按日期分组 subPropertyGroupByExpireDateVoList）、balanceComponentVoList（金额组成+转赠次数）、deductionDetailVoList、propertyVoGroupList（聚合卡子卡）
- **子卡过滤特例**：子卡未开卡（openCard=false）且无赠金 → 不返回。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1203-1213]

### 10.3 PropertyDetailResultVO（详情出参容器）
property（单卡 PropertyVO）、transactionRecordList（PageResult<TransactionRecordVO>）、extMap（扩展信息）、propertyVOList（批量场景）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 463-478, 526-529]

### 10.4 TransactionRecordVO（流水）
amount、transactionTime、orderId、remark、type、transactionType、fundsType、subType、categoryType、extMap（含赠金 giverPin、转赠场景、红包过期时间等）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1090-1125, 891-908]

---

## 十一、与现有 Core 文件的对账结论

- 原 `my-cards.md` 仅含 JSF 接口表 + Color 网关说明 + 流程方法映射（来源为研发文档，未落到代码细节）。本次基于代码全量重建。
- 验证保留：`queryVirtualCardBaseInfo / queryVirtualCardForPage / queryPropertyDetailById` 三个主查询接口与方法名映射，与代码一致。
- 新增（代码新发现）：策略两级路由机制、三源（本金/赠金/膨胀金）并行查询与合并规则、三类结果码聚合的"降级当成功"规则、详情入口 checkParam 全枚举、列表内存分页/排序/置顶、聚合卡合并、9 类配置开关、旧卡转移轮询状态机（status==6 终态）。
- ⚠️ 待确认：`vendorIdSubTypeMap` 仅支持的卡子类型数值——代码以 `SubPropertyTypeEnum.MEAL_BRAND_CARD` 枚举为准，但源码注释存在 1084/1089 不一致（需以枚举定义文件核实具体 subTypeId）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 117-123]
- ⚠️ `MyVirtualCardService` 还含充值/转充/协议等方法，不属于"我的卡查询"模块范畴，本文件仅在接口表中列出占位、不展开（归属充值/转充模块）。其中 quickOpenMemberCardAPI（快速开通会员卡）2026-11 改走 CRM 批量开卡接口并前置查用户标（Color 入参形态不变），实现口径详见 global.md。[core:代码分析 2026-11 MyVirtualCardApiServiceImpl.java 258-321 快照d64d594a]

> Color 网关（App 端）通过 `Map<String,Object>` 入参适配同等查询能力 [原研发文档来源保留，未在本次代码范围内复核]。

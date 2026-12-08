# Core 知识：商详展示域

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-07-10（代码快照 43de5317c，新增 §17 vendor 批量查询能力）

> 说明：本域为纯展示/聚合类查询，不含写操作。商详卡权益楼层的"推档位"逻辑属 recommendation 域（CardRightRechargeInfoStrategy），本域只记录展示入口/聚合，推档位细节详见 recommendation 域。
> 本文件含类名/接口名/行号，仅供内部验证；PRD 输出须转为业务语言，不出现技术名词。

---

## 1. 域定位与边界

商详展示域负责在商品详情页及相关页面展示卡相关信息，包括四类查询能力：
1. **按卡 ID 查详情**（商详核心）——查单张卡的余额、明细、扩展信息 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/136-167]
2. **资产汇总查询**——查购物卡数量+总余额聚合 [core:代码分析 QueryGiftCardBaseInfoStrategy.java doBusiness/93-117]
3. **充值档位信息入口**（商详卡权益楼层入口）——路由到各卡类型的档位查询策略 [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64]
4. **E 卡/沃尔玛卡分页查询**——可用/不可用卡分页列表 [core:代码分析 QueryVirtualCardService.java doBusiness/56-94]

排序/置顶能力位于**分页列表查询**（QueryGiftCardForPageStrategy），非按卡 ID 详情查询。 [core:代码分析 QueryGiftCardForPageStrategy.java topGiftCard/387-418]

---

## 2. 对外接口总览

JSF 出口集中在 `MyVirtualCardService` / `VirtualCardService` / `MyVirtualCardApiService` 三类门面，门面只做转调，业务在 `*Service`(AbstractApi*) 编排、`*Strategy` 执行。

| 业务能力 | JSF 门面方法 | 编排 Service | 执行 Strategy | 入参 | 出参 |
|---------|------------|-------------|--------------|------|------|
| 按卡 ID 查详情（商详核心） | `MyVirtualCardService.queryPropertyDetailById` | QueryVirtualCardDetailByIdService | QueryGiftCardBaseInfoByIdStrategy | PropertyDetailQueryParam | Result\<PropertyDetailResultVO\> |
| 资产汇总查询 | `MyVirtualCardService.queryVirtualCardBaseInfo` | （直接走策略） | QueryGiftCardBaseInfoStrategy | PropertyQueryGroupParam | Result\<List\<PropertyGroupVO\>\> |
| 充值档位信息入口 | `MyVirtualCardService.queryVirtualCardRechargeInfo` | QueryVirtualCardRechargeInfoService | 按卡类型路由（见 §10） | RechargeInfoGroupQueryParam | Result\<List\<RechargeInfoVo\>\> |
| E 卡/沃尔玛分页查询 | `VirtualCardService.queryVirtualCard` | QueryVirtualCardService | 按 queryType 路由 adapters | VirtualCardPageParam | VirtualCardPageResult |
| 按卡 ID 查详情（Map 入参版） | `MyVirtualCardApiService.queryPropertyDetailById` | QueryVirtualCardDetailByIdService | 同上 | Map\<String,Object\> | Result\<PropertyDetailResultVO\> |
| 档位信息（Map 入参版） | `MyVirtualCardApiService.queryVirtualCardRechargeInfo` | QueryVirtualCardRechargeInfoService | 同上 | Map\<String,Object\> | Result\<List\<RechargeInfoVo\>\> |

来源：[core:代码分析 MyVirtualCardServiceImpl.java 97-252]、[core:代码分析 VirtualCardServiceImpl.java queryVirtualCard/61-63]、[core:代码分析 MyVirtualCardApiServiceImpl.java 84-136]

策略名常量：[core:代码分析 MethodConstants.java 13/39/49/69/74/180]
- `queryVirtualCardStrategy`(13)、`queryVirtualCardBaseInfoStrategy`(39)、`queryVirtualCardBaseInfoByIdStrategy`(49)、`queryGiftCardRechargeInfoStrategy`(69)、`queryMonthlyCardRechargeInfoStrategy`(74)、`queryShoppingRefundGiveStrategy`(180)

---

## 3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）

### 3.1 入参 PropertyDetailQueryParam / QueryPropertyDetailParam 关键字段
[core:代码分析 QueryPropertyDetailParam.java 11-90]

| 字段 | 含义 | 备注 |
|------|------|------|
| pin | 用户标识 | 必填 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/101] |
| type | 资产类型 | 仅支持 2(红包)、3(购物卡)，详情查询主走 3 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/104] |
| subTypeList | 子资产类型列表 | 如 1081 超市卡、PZJ 膨胀金 |
| fundsTypeList | 资金类型 | 1=本金，2=赠金 [core:代码分析 QueryPropertyDetailParam.java 25-28] |
| id | 卡号（查红包流水时为红包 id） | 单卡查询 |
| queryItemList | 查询项 | 见 §4，最多 3 项 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkQueryItem/1430-1440] |
| transactionTypeList | 交易类型 | 1=充值，2=消费 |
| idSubTypeMap | 卡 ID→子类型映射 | 批量查询用 |
| vendorId / vendorIdSubTypeMap | 商家 ID 维度 | 仅外卖品牌卡(1089) 支持按商家 id 查 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/118-126] |
| mixTransactionWithIndex | 本/赠金明细是否混排 | 默认 false |

### 3.2 入参校验（checkParam）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/99-133]
1. param、pin、queryPropertyDetailParam 非空
2. type 仅允许 3 或 2
3. queryItemList 必须全部为合法查询项
4. idSubTypeMap 非空时：size ≤ `metaData.getGiftCardMaxQuerySize()`（超限报错）；每个 mid 与 subType 必须匹配
5. id、idSubTypeMap、vendorId、vendorIdSubTypeMap 不可同时为空
6. vendorIdSubTypeMap 非空时 subType 只能为 1089（外卖品牌卡）
7. vendorId 非空时 subTypeList 必须仅含 1089
8. 查询项含 BALANCE_COMPONENT(金额组成) 时，卡类型必须属于"存在转赠场景"的类型（BALANCE_TRANSFER_TYPE_SET 或聚合饭卡 GROUP_MEAL_CARD），否则报"该卡类型不存在转赠场景，暂不支持查询余额组成"

### 3.3 主流程分支（doBusiness → queryShoppingCardInfoById）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/136-167, queryShoppingCardInfoById/196-217]
- 仅当 type == 3(SHOPPING_CARD_TYPE) 时处理；type 为 3 但 subTypeList 为空时，兼容默认填时尚卡 1082 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/146-148]
- **批量分支**：idSubTypeMap 或 vendorIdSubTypeMap 非空 → 走 `queryShoppingCardInfoByIdListAsync`（异步并发，见 §3.4）
- **单卡分支**：否则顺序执行三段查询并合并：
  1. 查余额 `queryBalanceById`（§5）
  2. 查明细 `queryTransactionRecordsById`（§6）
  3. 查扩展信息 `queryExpInfoById`（§7）
  4. 合并 `buildResultWithData`（§8 结果码合并）

### 3.4 批量异步分支（queryShoppingCardInfoByIdListAsync）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryShoppingCardInfoByIdListAsync/283-303]
- 前置：仅当 queryItems 含 BALANCE 才执行，否则直接返回空成功
- 通过线程池 `jsfTaskExecutor` 并发提交三个任务，各自 **1 秒超时**（超时记 error 返回 null，不抛断）：
  1. 膨胀金 `queryExpansionById`（按 idSubTypeMap 中 subType=PZJ 的活动 id 查）
  2. 礼品卡余额 `queryCardListResultDTO`（myGiftCardServiceRpc.queryCardBalance）
  3. 可用红包 `queryUsableHongBaoList`
- 合并 `buildPropertyVOList`（§8）

---

## 4. 查询项 / 资产类型 / 资金类型枚举

### QueryItemTypeEnum（查询项 code）
[core:代码分析 QueryItemTypeEnum.java 7-15]

| code | 枚举 | 含义 |
|------|------|------|
| 1 | BALANCE | 查余额 |
| 2 | TRANSACTION | 查明细 |
| 100 | EXP_INFO | 查扩展信息（卡底图、品牌等） |
| 101 | BALANCE_COMPONENT | 查金额组成（转赠次数） |
| 102 | BALANCE_EXPIRE_INFO | 本金最近过期时间和金额 |
| 0 | JUST_BALANCE | 仅余额 |
| 500 | UNKNOWN | 未知 |

### PropertyTypeEnum（资产类型 type）
[core:代码分析 PropertyTypeEnum.java 3-28]

| type | 枚举 | 名称 |
|------|------|------|
| 1 | JING_BEAN | 京豆 |
| 2 | HONG_BAO | 红包 |
| 3 | SHOPPING_CARD | 购物卡 |
| 4 | MONTHLY_CARD | 月卡 |
| 5 | E_CARD | E 卡 |

### FundsTypeEnum（资金类型）
[core:代码分析 FundsTypeEnum.java]
- 1 = PRINCINPAL_SHOPPING_CARD_TYPE 购物卡本金（对应 SHOPPING_CARD）
- 2 = CASH_GIFT_SHOPPING_CARD_TYPE 购物卡赠金（对应 HONG_BAO/红包体系）
- -1 = UNKNOWN unknown 未知（getByType 兜底返回值，对应 PropertyType null）[core:代码分析 FundsTypeEnum.java 15]

### SubPropertyTypeEnum（子资产类型，展示数据归属判定）
[core:代码分析 SubPropertyTypeEnum.java 13-50]

| subTypeId | 名称 | 红包体系(hongbaoOrg) | bizType | cardType | isGiftCard |
|-----------|------|---------------------|---------|----------|-----------|
| 1080 | 储值卡不含超市卡 | - | - | -1 | false |
| 1081 | 超市卡 | JD_CHAO_SHI | 7 | 1 | - |
| 1082 | 时尚卡 | Fashion_Card | 9 | 2 | - |
| 1083 | 超市卡册 | - | - | -1 | - |
| 1084 | 外卖卡 | Takeout_Card | 10 | 1 | - |
| 1085 | 健康卡 | Health_Card | 11 | 1 | - |
| 1086 | 家装卡 | Decoration_Card | 12 | 1 | - |
| 1087 | 图书卡 | Book_Card | 13 | 1 | - |
| 1088 | 健康品牌卡 | Brand_Health_Card | 14 | 2 | - |
| 1089 | 外卖品牌卡 | Takeout_Brand_Card | 15 | 2 | - |
| 1090 | 员工饭卡 | - | 17 | 1 | - |
| 1091 | 企业 B 饭卡 | - | 18 | 1 | - |
| PZJ | 膨胀金 | - | - | -1 | - |
| CZJ | 储值金 | - | - | -1 | - |
| GWK | 购物卡 | - | - | -1 | - |
| GROUP_MEAL | 聚合卡-饭卡 | - | 0 | 1 | - |
| GROUP_BRAND_MEAL | 聚合卡-饭卡 | - | 0 | 2 | - |
| 3 | E 卡 | - | - | 1 | true |

- cardType: 1=品类卡，2=品牌卡（影响查询拆分）
- isGiftCard（赠品是否礼品卡）：仅 E_CARD(3)=true、PREPAID_CARD(1080)=false，其余默认 false（E卡判定用）[core:代码分析 SubPropertyTypeEnum.java 15-49]
- hongbaoOrgFlag（红包体系 64 位标记）：用于 getSubPropertyTypeEnumByOrgFlag 反查、赠金绑定 bindPrincipalWithGiftDetail [core:代码分析 SubPropertyTypeEnum.java 15-49]
- mid 与 subType 校验：膨胀金(PZJ)、E 卡恒匹配；其他卡按 mid 前缀(bizType)匹配，`getBizTypeFromMid` 取 mid 中 "-" 前的段 [core:代码分析 SubPropertyTypeEnum.java checkMidAndSubType/166-195]

---

## 5. 余额聚合逻辑（queryBalanceById）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceById/539-594]
按以下顺序聚合，任一关键查询失败即整体降级（SYSTEM_DEGRADATION）：
1. 查询项须含 BALANCE 或 JUST_BALANCE，否则跳过返回空成功
2. 查本金：`myGiftCardServiceRpc.queryCardDetailById` 取本金卡详情；失败→降级
3. 查金额组成（转赠次数）：仅当卡类型 `checkNeedQueryBalanceComponent` 且无子卡（或子卡命中），且开关 `isQueryTradeBalanceComponent` 开 + 查询项含 BALANCE_COMPONENT 时，调 `tradeAccountServiceRpc.getBalanceComponent`，资产代码固定 `STORED_VALUE_FOOD_CARD` [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryBalanceComponent/219-228, getTradeAccountQueryParamDto/236-242]
4. 查赠金：`queryHongBaoDetailById` 取红包余额（getUsableBalance）；失败→降级
5. 聚合本+赠金：`mergeGiftInfoToPrincipal` 把赠金按红包体系(orgFlag)+memberId 绑定到本金/子卡，累加 giveAmountTotal、acceptBonusBalance [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java mergeGiftInfoToPrincipal/621-640, addAmountToPrincipal/645-662]
6. 仅本金、赠金两路均 SUCCESS 时整体置 SUCCESS

聚合卡（mid 前缀为 BIZ_TYPE_FOR_GROUP）：赠金 memberId 列表需通过 `getHongBaoRelatedMemberIdList` 展开；外卖品牌饭卡需先 `queryMemberAndVendorMapping` 查开卡信息取子项 mid，当前红包明细只支持查单个体系（多体系未来改造）。 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java getHongBaoRelatedMemberIdList/954-994]

---

## 6. 明细查询逻辑（queryTransactionRecordsById）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/719-769]
1. 查询项须含 TRANSACTION，否则返回空成功
2. 按 fundsTypeList 分别查：
   - 含 1(本金) → `queryCardDetailById` 查本金明细，带分页游标(prePage/nextPage/totalCount)
   - 含 2(赠金) → `queryHongBaoDetailById`(TRANSACTION) 查红包流水
3. **本/赠金混排**：当 mixTransactionWithIndex=true 且 fundsTypeList>1 时，合并后按 transactionTime 倒序（null 置最后），limit 为 pageSize；并生成本金游标(bjIndex)/赠金游标(zjIndex) `PageIndexVo` 用于翻页 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryTransactionRecordsById/757-764, getPageIndexVo/771-789]
4. 红包流水转换：交易类型经 `TransactionTypeEnum.getByBonusSendOperateType` 映射；红包过期时间 `fillExtInfoToHongBaoDetail` 反查 getUsableHongBaoList 后回填到明细 extMap [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertHongBaoRecordDTO2TransactionRecordDTO/876-921, fillExtInfoToHongBaoDetail/833-864]

---

## 7. 扩展信息查询（queryExpInfoById）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpInfoById/1065-1081]
- 查询项须含 EXP_INFO，否则返回空成功
- 调 `queryCardDetailById`(EXP_INFO) 取卡的 extMap（注释明确：卡底图、品牌等），放入出参 extMap

---

## 8. 结果聚合与结果码（展示降级判定）

### 单卡分支 buildResultWithData
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/497-530]
- 余额、明细、扩展三者**任一 finish** → 整体 finish=true
- 默认 code=INCOMPLETE；三者全 SUCCESS → SUCCESS；三者全 SYSTEM_EXCEPTION → SYSTEM_EXCEPTION；任一 SYSTEM_DEGRADATION → 置 SUCCESS（降级视为成功展示）
- 出参填充：property(本金，资源标 LPK)、transactionRecordList(明细)、extMap(扩展)

### 批量分支 buildPropertyVOList
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildPropertyVOList/430-486]
- 三路结果(礼品卡、红包、膨胀金)独立判定成功
- 礼品卡+红包均成功 → 合并为购物卡 PropertyVO（propertyMergeUtil.convertCardDTO2PropertyVO）
- 膨胀金成功 → 追加膨胀金 PropertyVO（资源标 EXPANSION）
- (礼品卡且红包成功) 或 膨胀金成功 → 整体成功；否则 SYSTEM_DEGRADATION

---

## 9. 出参字段（PropertyVO 展示语义）

商详详情/列表统一返回 `PropertyVO`，PropertyDetailResultVO 包裹 property（单卡）+ propertyVOList（多卡）+ transactionRecordList + extMap。关键展示字段（[core:代码分析 PropertyVO.java 14-368]，赋值见 convertCardDetailInfoDTO2PropertyVO/1133-1217）：

| 字段 | 业务含义 |
|------|---------|
| id / key | 卡号 / 卡密 |
| memberId | 礼品卡唯一标识（我京查店铺列表用） |
| typeId / subTypeId / subTypeName | 资产类型 / 子类型 / 子类型名（卡品牌名） |
| balance | 总余额 = 本金余额 + 赠金余额 |
| principalBalance | 本金余额（直接取本金余额字段；canRefundAmount/canNotRefundAmount 各自独立取值，非"本金=可退+不可退"加总） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertCardDetailInfoDTO2PropertyVO/1143-1150] |
| subBalance | 赠金余额（giveAmountTotal） |
| canRefundAmount / canNotRefundAmount | 可退本金 / 不可退本金 |
| acceptPrincipalBalance / acceptBonusBalance | 受赠本金余额 / 受赠赠金余额 |
| usedGiftAmount / unUsedGiftAmount / nonRefundableGiftAmount | 已用赠金 / 未用赠金 / 不可退赠金 |
| canRefundFeeAmount / canNotRefundFeeAmount | 可退费项 / 不可退费项 |
| subPropertyDetailVOList | 子资产（赠金）明细，按过期时间(timeEnd)升序排序 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertCardDetailInfoDTO2PropertyVO/1167-1176] |
| subPropertyGroupByExpireDateVoList | 按到期日(yyyy-MM-dd)分组的赠金金额汇总 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java handleSubPropertyGroupByDateAfterSort/1260-1287] |
| balanceComponentVoList | 余额组成（含转赠次数 transferCnt） |
| exchangeUrl / propertyDetailsUrl / subPropertyListUrl | 去使用链接 / 明细页链接 / 子资产列表页链接 |
| showIcon / showStyle / logoUrl / brandPicUrl | 类型图标 / 底色 / logo / 品牌图 |
| ableDesc / disableDesc | 可用范围描述 / 不可用范围描述 |
| resource / uuid | 资产来源(LPK 礼品卡/EXPANSION 膨胀金) / 唯一标识(resource_id) |
| propertyVoGroupList | 多卡聚合结构（多张饭卡聚合） |
| memberSubType | 卡品牌子类型（识别信用饭卡） |

子卡过滤规则：用户未开过卡(openCard=false) 且无赠金 → 不返回该子卡。 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertCardDetailInfoDTO2PropertyVO/1206-1209]
本金过期详情：仅当本金有 expireSoonCardInfoDTO（最近过期时间+金额）时，才追加本金自身的 SubPropertyDetailVO（createSelfDetailVO）。 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1181-1184, createSelfDetailVO/1490-1508]

---

## 10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）

[core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64, getRechargeInfoQueryStrategyNameList/161-178]
商详卡权益楼层的档位查询入口，按入参列表中每项 type 路由到不同策略：

| 入参 type | 路由策略 |
|----------|---------|
| 3 (购物卡) | giftCard_queryGiftCardRechargeInfoStrategy |
| 4 (月卡) | giftCard_queryMonthlyCardRechargeInfoStrategy |
| 5 (E 卡) | giftCard_queryShoppingRefundGiveStrategy |

- 单策略 → 直接 `getListResult`；多策略 → 线程池并发提交后 `mergeResult` 合并 [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/55-63]
- **后置两步过滤**（doBusiness 尾部）[core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/74]：
  - `applyRechargePriceFilterByCalVersion`：extMap 带 calVersion 时按 `RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionMap` 过滤档位，过滤后为空则移除该活动
  - `fillRechargeUrlForPriceInfos`：extMap 带 needRechargeUrl 时按 subType 从 `metaData.defaultShoppingCardRechargeUrlConfigMap` 拼充值链接
- 合并结果码：全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；全 SYSTEM_DEGRADATION→SYSTEM_DEGRADATION；否则 INCOMPLETE [core:代码分析 QueryVirtualCardRechargeInfoService.java mergeResult/115-122]
- **推档位/上浮/验资等档位计算细节属 recommendation 域（CardRightRechargeInfoStrategy），本域只负责入口路由与结果合并，不展开。详见 recommendation 域。**

---

## 11. 排序 / 置顶规则

### ShopCradTopIdEnum（购物卡置顶 id）
[core:代码分析 ShopCradTopIdEnum.java 9-12]

| 枚举 | id | 含义 |
|------|----|----|
| EXPANSION | expansionTopId | 膨胀金置顶 ID |
| TOP_MID | topMemberId | memberId 置顶 |

### 置顶逻辑（topGiftCard）
[core:代码分析 QueryGiftCardForPageStrategy.java topGiftCard/387-418]
- 作用域：**分页列表查询**（QueryGiftCardForPageStrategy），非按卡 ID 详情查询
- 入参 extMap 携带 `expansionTopId` 时：把 activityId 匹配的膨胀金 PropertyVO 从原位移除并插到列表首位（index 0），同时回填到结果 extMap
- 入参 extMap 携带 `topMemberId` 时：把 memberId 匹配的 PropertyVO 移到列表首位，同时回填到结果 extMap
- 两个置顶可叠加，后执行的 topMemberId 最终在更前（每次都插 index 0）
- 未传置顶 id 时按底层返回的原始顺序，不重排

---

## 12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）

[core:代码分析 QueryVirtualCardService.java doBusiness/56-94]
> E 卡与购物卡是两条不同路径，本接口走 E 卡侧（含沃尔玛品牌卡）。
- 入参校验：page(pageIndex/pageSize)、originId、businessEnv.pin、products、queryCount、queryType 必填；queryType 为 3 或 10000（含沃尔玛卡）时 cardListPageFirstTime（进结算页次数）必填 [core:代码分析 QueryVirtualCardService.java checkParam/34-53]
- 按 `QueryTypeEnum.getAdapters()` 决定要执行的查询策略集合，逐个执行后合并 [core:代码分析 QueryVirtualCardService.java doBusiness/64-93]
- **E 卡+沃尔玛合并为 E_WALMART，沃尔玛卡展示在前**：先追加沃尔玛结果再追加 E 卡结果；沃尔玛的全局可用/不可用 SKU 不并入 E 卡 [core:代码分析 QueryVirtualCardService.java mergeEcardAndWalmartResult/179-208, appendVirtualCardResult/218-245]
- 领货码(COLLAR)、福粒(FULI) 结果各自映射到独立计数/金额字段

### QueryTypeEnum（分页查询类型，可用维度 available：1 可用 / 0 不可用 / -1 全部）
[core:代码分析 QueryTypeEnum.java 14-40]

| code | 含义 | adapters |
|------|------|---------|
| 0 | 所有卡分页（E 卡+领货码） | GIFT_CARD |
| 1 / -1 | 可用 / 不可用 E 卡分页 | GIFT_CARD |
| 2 / -2 | 可用 / 不可用领货码分页 | GIFT_CARD |
| 3 / -3 | 可用/不可用 E 卡+沃尔玛卡分页 | GIFT_CARD + BRAND_CARD |
| 4 / -4 | 可用 / 不可用福粒卡分页 | GIFT_CARD |
| 5 / -5 | 可用 / 不可用购物卡分页 | GIFT_CARD |
| 6 / -6 | 可用 / 不可用外卖卡分页 | GIFT_CARD |
| 7 / -7 | 可用 / 不可用品牌饭卡分页 | GIFT_CARD |
| 8 | 品牌饭卡月卡代我充分页 | GIFT_CARD |
| 10000 | 所有卡分页（礼品卡+福粒+沃尔玛卡） | GIFT_CARD + BRAND_CARD |

---

## 13. 资产汇总查询（QueryGiftCardBaseInfoStrategy）

[core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/127-155]
> 区别于按卡 ID 详情：本接口返回购物卡的**数量+总余额聚合**（PropertyGroupVO），用于资产/钱包首页聚合展示，不返回单卡明细。
- 并发查三路（各 1000ms 超时）：礼品卡数量金额 `queryCardCountAndAmount`、红包余额 `getUsableBalance`、膨胀金数量金额 `queryExpansionMoneyAmountAndCount` [core:代码分析 QueryGiftCardBaseInfoStrategy.java queryShoppingCardInfo/138-144]
- 数量合并规则：礼品卡有数据算其 count；无超市卡但有红包时数量+1；膨胀金按可用数累加 [core:代码分析 QueryGiftCardBaseInfoStrategy.java buildPropertyWithResults/216-264]
- 聚合卡类型按 `cardTypeGroupMap` 把子类型余额合并到父类型 [core:代码分析 QueryGiftCardBaseInfoStrategy.java mergePropertyForGroup/165-192]

---

## 14. 空态 / 降级处理（汇总）

| 场景 | 行为 | 来源 |
|------|------|------|
| 购物卡详情整体开关关 | degradation()=true，返回 SYSTEM_DEGRADATION，不查底层 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java degradation/185-187] |
| 礼品卡查询开关关 | 余额/列表返回空数组，视为成功 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryCardListResultDTO/322-330] |
| 红包查询开关关 | 返回 SYSTEM_DEGRADATION 空结果 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryUsableHongBaoList/357-361] |
| 膨胀金查询开关关 | 返回空成功 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpansionById/1510-1516] |
| 单路降级、其他路成功 | 整体置 SUCCESS（降级当成功展示） | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/519-524] |
| 异步任务超时(1s) | 记 error 返回 null，不阻断其他路 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java handleAsyncResult/341-349] |
| 策略不可用(checkStrategy=false) | 编排层返回 SYSTEM_DEGRADATION | [core:代码分析 QueryVirtualCardDetailByIdService.java doBusiness/43-49] |

### 降级开关清单（metaData）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java / QueryGiftCardBaseInfoStrategy.java 多处引用]
- `isQueryShoppingCardSwitch` — 购物卡汇总查询总开关
- `isQueryShoppingCardGiftSwitch` — 礼品卡查询开关（详情 degradation 依据）
- `isQueryShoppingCardHongbaoSwitch` — 红包(赠金)查询开关
- `isQueryShoppingCardExpansionSwitch` — 膨胀金查询开关
- `isQueryTradeBalanceComponent` — 金额组成(转赠次数)查询开关
- `isMidBuildSwitch` — mid 构建/筛选开关（vendorId→mid 兼容）
- `getGiftCardMaxQuerySize` — 批量查询 idSubTypeMap 上限

---

## 15. 商详按卡 ID 查 vs "我的卡"列表查 区别

| 维度 | 按卡 ID 查详情 (QueryGiftCardBaseInfoByIdStrategy) | 资产列表查 (QueryGiftCardForPageStrategy) | 资产汇总查 (QueryGiftCardBaseInfoStrategy) |
|------|------|------|------|
| 入口 | queryPropertyDetailById | queryVirtualCardForPage | queryVirtualCardBaseInfo |
| 粒度 | 单卡/指定卡集合的余额+明细+扩展 | 多卡分页列表 | 数量+总余额聚合 |
| 出参 | PropertyDetailResultVO（property + 明细 + extMap） | PageResult\<PropertyVO\> | List\<PropertyGroupVO\> |
| 明细 | 返回交易流水（可本赠混排） | 不返回明细 | 不返回明细 |
| 置顶/排序 | 无 | 有（ShopCradTopIdEnum 膨胀金/memberId 置顶） | 无 |
| 分页 | 明细分页 | 卡列表分页 | 无 |

---

## 16. RPC 依赖清单

| RPC 接口 | 用途 | 来源 |
|----------|------|------|
| IMyGiftCardServiceRpc | 查卡详情(queryCardDetailById)、卡余额(queryCardBalance)、卡数量金额(queryCardCountAndAmount)、卡列表(queryGiftCardList)、开卡映射(queryMemberAndVendorMapping) | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 65] |
| IMyHongBaoBalanceServiceRpc | 红包可用余额(getUsableBalance)、可用红包列表(getUsableHongBaoList)、红包明细(getHongBaoDetail) | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 67] |
| IMyExpansionMoneyServiceRpc | 膨胀金金额(queryExpansionMoneyAmountInfoById)、膨胀金数量金额(queryExpansionMoneyAmountAndCount) | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 69] |
| ITradeAccountServiceRpc | 余额组成/转赠次数(getBalanceComponent)，资产代码 STORED_VALUE_FOOD_CARD | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 72] |
| GiftCardQueryService（外部礼品卡 SOA） | 按 SKU 查可用卡(queryAllCardsBySkus)、直充校验(checkRechargeToDirectUse) | [core:代码分析 GiftCardQueryServiceImpl.java 70-122] |

> GiftCardStorageQueryServiceRpcImpl.queryCardTransferResult（旧卡转移结果查询，轮询 status==6，1s 超时）属退卡/转移逆向链路，非商详正向展示，仅备注存在。 [core:代码分析 GiftCardStorageQueryServiceRpcImpl.java queryCardTransferResult/39-57]

---

## 17. 按商家 ID（vendorId）批量查询能力（2026-07 新增）

> 面向店铺/直播等"商家维度"展示场景：给定一批商家 ID + pin，批量查该用户在这些商家下的卡余额（能力 A）或充值活动+档位（能力 B）。区别于 §3 按卡 ID 查、§13 资产汇总查——本能力以**商家 ID 为聚合维度**。QPS 目标 3000（店铺会员 tab）。

### 17.1 两个独立能力入口

| 能力 | JSF 门面方法 | 编排 Service | 执行 Strategy | 出参 |
|------|------------|-------------|--------------|------|
| A. 按商家 ID 批量查卡余额 | `MyVirtualCardService.queryCardBalanceByVendor`（+Color 版 `queryCardBalanceByVendorAPI`） | QueryCardBalanceByVendorService | QueryGiftCardBalanceByVendorStrategy | Result\<List\<PropertyVO\>\> |
| B. 按商家 ID 批量查充值活动+档位 | `MyVirtualCardService.queryRechargeInfoByVendor`（+Color 版） | QueryRechargeInfoByVendorService | QueryGiftCardRechargeInfoByVendorStrategy | Result\<List\<RechargeInfoVo\>\> |

> ⚠️ 代码与研发 TRD 的差异（以代码为准）：TRD 设计"一个 VendorCardQueryService 承载 A+B"，实际代码拆成**两个独立 Service + 两个独立 Strategy**；TRD 说能力 A 复用 PropertyQueryGroupParam 加字段，实际**新建了独立入参 VendorCardBalanceQueryParam**。
[core:代码分析 QueryCardBalanceByVendorService.java doBusiness/36-64]
[core:代码分析 QueryRechargeInfoByVendorService.java doBusiness]
[core:代码分析 QueryGiftCardBalanceByVendorStrategy.java doBusiness/88-121]

### 17.2 能力 A：按商家 ID 查余额（三步）

入参 `VendorCardBalanceQueryParam`：pin（必填）、vendorIdList（必填，商家 ID 列表，支持批量）、subType（必填，卡子类型）、businessEnvVO、uniformBizInfo、extMap。
[core:代码分析 VendorCardBalanceQueryParam.java 全字段]

1. **查卡品牌**：调礼品卡 `queryStorageManageMidListByVendor(vendorIdList, bizType)` 拿到每个商家下的卡品牌列表，按 vendorId 分组，汇总去重所有卡的 memberId。无卡返回空成功。底层 `IPromotionService.queryStorageManageMidList(QueryStorageCmd{venderIdList, businessType, pageNo=1, pageSize=200(QUERY_STORAGE_MID_PAGE_SIZE), queryCardBrand=true})`，**只取第 1 页、无翻页循环**——单次 vendor 数或品牌数 >200 时结果被静默截断（PRD 边界风险）。[core:代码分析 MyGiftCardServiceRpcImpl.java queryStorageManageMidListByVendor/1050]
2. **并行查余额（各 1 秒超时）**：线程池并发两路——(a) 本金 `queryCardBalance(pin, memberIds)`；(b) 赠金 `getUsableHongBaoList(pin, [该 subType 对应的红包体系 hongbaoOrg])`。超时/异常返回空 Map，不中断主流程。
3. **按商家聚合组装**：每个 vendorId 构造顶层 PropertyVO（该商家总本金+总赠金+总余额），内部按 memberId 逐卡组装子 PropertyVO（单卡本金/赠金/余额/赠金明细/按到期日分组）。
[core:代码分析 QueryGiftCardBalanceByVendorStrategy.java doBusiness/88-121 queryPrincipalBalanceByMembers/146-172 queryBonusByOrg/179-202 assembleVendorPropertyVO/207-263]

### 17.3 能力 B：按商家 ID 查充值活动 + 推荐选优

入参 `RechargeInfoGroupQueryParam`（含 rechargeInfoQueryParamList，每项带 vendorId/subType/activityType）。
**入参强约束**（checkParam）：列表内所有项的 subType 必须一致、activityType 必须一致（同卡类型同活动）；未跳过风控时 riskInfoVo.eid 必填。
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java checkParam/66-99]

主流程：查卡品牌（推荐模式下做**入会过滤**：卡的入会信息 subMemberInfo 非空才保留）→ 查充值活动 `queryGiftCardRechargeInfoV2` → **风控抹赠金**（见 §17.4）→ DTO 转 VO（回填 vendorId/卡名/开卡信息到 extMap）。
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java doBusiness/108-195 buildRechargeInfoParams/230-250]

**推荐模式选优算法**（extMap["recommend"]=="true" 时，按 vendorId 分组各选一张最优卡 pickBest）：
1. 跳过无档位的卡
2. 取该卡**第一个"赠金>0 且充值额>0"的档位**（不是绝对第一档，过滤掉无赠金档位）
3. 算力度比 = 赠金 ÷ 充值额（保留 4 位，四舍五入）
4. 取力度比最大的卡；力度比相同时取活动 ID 字典序最大的卡
5. 该商家下无任何卡有赠金档位 → 该商家无推荐结果（被过滤）
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java applyRecommendByVendor/256-272 pickBest/274-306]

> ⚠️ 代码与 TRD 差异（以代码为准）：TRD 说推荐卡在出参 extMap 标记 "recommended"="true"，实际代码 `pickBest` **只做过滤（每商家留一张），未设任何推荐标记 extMap**。若 PRD 涉及"如何告知调用方哪张是推荐卡"，此点须产研确认。

**充值链接拼接**（extMap["RECHARGE_INFO_FILL_URL"]=="true" 时）：读 `metaData` 中按 subType 的充值链接配置，调 `RechargeHelper.buildRechargeUrl(config, vo, 档位, channel, null)`（channel 来自 extMap["URL_CHANNEL"]），结果填到档位的 rechargeUrl。
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java applyRechargeUrl/311-332]

**折扣率计算**（转换时写入档位 extMap["discountRate"]）：折扣率 = 充值额 ÷（充值额 + 赠金）（保留 2 位，向下取整）；档位按充值额升序排序。
[core:代码分析 CardRechargeInfoConvertHelper.java 116-142]

### 17.4 风控抹赠金机制（RechargeRiskHelper，充值活动查询链路共用）

充值活动查询完成后触发一次风控判断，命中即抹掉本次返回的所有卡所有档位的赠品信息。**老的购物卡充值查询链路（QueryGiftCardRechargeInfoStrategy）与新的 vendor 查询链路共用此 helper**（原逻辑从老 Strategy 抽出，避免两份漂移）。

**短路条件（任一命中即跳过风控，返回原始赠金）**：
1. 查询结果为空/首张卡无档位
2. 风控总开关 `isQueryCSKPromotionRiskSwitch` 关闭
3. 调用方传 extMap["escapeRiskControl"]=="true"（主动跳过）

**主流程**：取首张卡首档作代表，构造风控入参（pin、userIp、价格=首档充值额、设备指纹 eid、风控场景 riskScene 由入口位置 position + 卡类型推出、是否投资金渠道）→ 调礼品卡 `promotionRisk` → 返回明确为"不通过"（isFinish 且 data==false）才抹除。

**抹除范围**：所有卡所有档位——赠品信息清空、赠金额置 0；卡级 extMap 打标记 riskMark="Failed risk control, gift info restricted."
[core:代码分析 RechargeRiskHelper.java checkAndEraseGift/84-117 eraseGiftAll/173-192 buildPromotionRiskParam/129-168]

> 🔧 待产研讨论（语义变更，研发已标"待 PRD 签字"）：**风控 RPC 异常时的兜底语义变了**。老逻辑：风控 RPC 异常会冒泡导致整个查询返回系统异常（查询整体不可用）。新逻辑：helper 内 catch（Throwable），异常时**不抹除、返回原始活动+赠金**（语义=风控不可用≠风控失败，向"业务连续"倾斜）。风控返回 null 时同样保守不抹。此改动使"风控失败"从"查询报错"变为"放行赠金"，需产品确认是否可接受。[core:代码分析 RechargeRiskHelper.java checkAndEraseGift/107-117]

### 17.5 vendor 能力降级开关

| 开关 / Key | 语义 |
|-----------|------|
| `isQueryShoppingCardSwitch` | 关闭 → 能力 A/B 整体降级（返回 SYSTEM_DEGRADATION） |
| `isQueryCSKPromotionRiskSwitch` | 关闭 → 跳过风控（不调 promotionRisk） |
| extMap["escapeRiskControl"]=="true" | 调用方主动跳过风控 |
| extMap["recommend"]=="true" | 开启推荐选优模式 |
| extMap["RECHARGE_INFO_FILL_URL"]=="true" | 开启充值链接拼接 |
[core:代码分析 QueryGiftCardBalanceByVendorStrategy.java degradation/318-320]
[core:代码分析 QueryGiftCardRechargeInfoByVendorStrategy.java degradation/359-361]

---

## 18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）

> 给定商品 SKU + pin，查该用户可用于这些 SKU 的全部适用卡（含赠金余额）。区别于 §3 按卡 ID 查、§13 资产汇总、§17 按商家查——本能力以 **SKU 维度**匹配适用卡。

- JSF：`VirtualCardQueryService.queryAllVirtualCardsBySkus(QuerySkuVirtualCardParam)` → `Result<CardQueryResultVo>` [core:代码分析 QueryAllVirtualCardsBySkusService.java][core:代码分析 QueryAllCardsBySkusStrategy.java doBusiness/80]
- 入参 `QuerySkuVirtualCardParam`：pin、businessEnvVO、cardTypeParamVoList、orderProductInfoVoList、uniformBizInfo。降级门 `!isQueryAllVirtualCardSwitch()`。
- **并行查两路**：(a) 适用卡 `giftCardQueryServiceRpc.queryAllCardsBySkus`；(b) 实名校验 `validateRealName`（needRealNameVerify 且 eid 非空时才查）。
- **赠金合并**：开关 `isQueryAllVirtualCardWithHongBaoSwitch` 开且红包体系 org 非空 → `getUsableHongBaoListForDSJ`，按 mid 合并进 CardSuitBalance（zjBalance/balance）。
- **doFilter 屏蔽信用充值的品牌饭卡**：subType=1089（外卖品牌卡）且 subMemberBusinessType 为 CREDIT(1)/MONTHLY_CREDIT(2) 时屏蔽，除非 remarkMap 标 cancelBlockCreditMealBrand。

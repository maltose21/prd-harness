# Core 知识：卡中台全局

> 来源：virtual-card-sdk 代码分析 + 研发文档。本文件为代码真相层。
> 最后更新：2026-06-23

## 系统定位

卡中台（virtual-card-sdk）是京东交易链路中的虚拟卡核心服务，统一管理和调度各类虚拟卡资产（京东E卡、品牌卡、超市卡、膨胀金、红包赠金等），为下单结算、充值履约、资金认领等场景提供标准化接口能力。核心能力：虚拟卡查询/选卡/用卡/回滚、混合结算、充值推荐与履约、跨境汇款自助认款。[来源:研发文档 01-系统概览.md]

技术底座：JSF（hessian序列化）+ JMQ4 + Quartz 定时任务 + MySQL（分表200张，pin哈希取模）+ JimDB 缓存 + LAF 配置中心 + 双机房主备容灾（LF/HT/MJQ）。[来源:研发文档 01-系统概览.md]

---

## 卡类型体系（代码权威：SubPropertyTypeEnum）

> 子资产类型枚举，是卡中台识别卡种的权威来源。字段：subTypeId（资产类型ID）、name（卡名）、cardType（品牌卡判定：1=品类卡，2=品牌卡，-1=资金/聚合类）、bizType（业务类型码）、hongbaoOrg（红包体系名）、isGiftCard（赠品是否礼品卡）。[core:代码分析 SubPropertyTypeEnum.java]

| subTypeId | 卡名（code） | cardType | 是否品牌卡 | bizType | hongbaoOrg | 核心场景/说明 |
|-----------|-------------|----------|-----------|---------|-----------|--------------|
| 3 | E卡 | 1 | 否 | — | — | 通用消费、赠礼（isGiftCard=true）|
| 1080 | 储值卡不含超市卡 | -1 | — | — | — | 储值卡（不含超市卡）|
| 1081 | 超市卡 | 1 | 否 | 7 | JD_CHAO_SHI | 超市品类消费 |
| 1082 | 时尚卡 | 2 | **是** | 9 | Fashion_Card | 时尚品类+品牌入会（需memberId）|
| 1083 | 超市卡册 | -1 | — | — | — | 超市卡册 |
| 1084 | 外卖卡（京东饭卡）| 1 | 否 | 10 | Takeout_Card | 外卖消费、周期充值 |
| 1085 | 健康卡 | 1 | 否 | 11 | Health_Card | 健康品类消费 |
| 1086 | 家装卡 | 1 | 否 | 12 | Decoration_Card | 家装品类消费 |
| 1087 | 图书卡 | 1 | 否 | 13 | Book_Card | 图书品类消费 |
| 1088 | 健康品牌卡 | 2 | **是** | 14 | Brand_Health_Card | 健康品牌入会 |
| 1089 | 外卖品牌卡 | 2 | **是** | 15 | Takeout_Brand_Card | 外卖品牌入会、信用充 |
| 1090 | 员工饭卡 | 1 | 否 | 17 | — | 企业员工福利 |
| 1091 | 企业B饭卡 | 1 | 否 | 18 | — | 企业B端 |
| PZJ | 膨胀金 | -1 | — | — | — | 营销类资产，可升级为E卡 |
| CZJ | 储值金 | -1 | — | — | — | 储值类资产 |
| GWK | 购物卡 | -1 | — | — | — | 通用购物卡 |
| GROUP_MEAL | 聚合卡-饭卡 | 1 | 否 | 0 | — | 聚合卡（饭卡）|
| GROUP_BRAND_MEAL | 聚合卡-饭卡 | 2 | **是** | 0 | — | 聚合卡（品牌饭卡）|

> 注：cardType=2（时尚卡/健康品牌卡/外卖品牌卡/GROUP_BRAND_MEAL）为品牌卡，其余品类卡 cardType=1，资金类（膨胀金/储值金/购物卡/储值卡/超市卡册）cardType=-1。E卡 isGiftCard=true。[core:代码分析 SubPropertyTypeEnum.java]
>
> 月卡（超级月卡权益包）不在 SubPropertyTypeEnum 中，作为顶层资产类型 PropertyType=4 管理（见下表）。[core:代码分析 PropertyTypeEnum.java]

### 顶层资产类型（PropertyTypeEnum）

> 顶层资产分类，与 SubPropertyTypeEnum 是不同维度。**注意：type=3 是「购物卡」，但 subTypeId=3 是「E卡」——type 与 subTypeId 含义不同，不可混用。** [core:代码分析 PropertyTypeEnum.java]

| type | 名称 |
|------|------|
| 1 | 京豆 |
| 2 | 红包 |
| 3 | 购物卡 |
| 4 | 月卡 |
| 5 | E卡 |

### 红包细分类型（PropertyCategoryEnum）

> 红包（PropertyType=2）下的细分体系。[core:代码分析 PropertyCategoryEnum.java]

| type | 名称 | 归属资产 |
|------|------|---------|
| RetailHongBao | 零售红包 | 红包（HONG_BAO）|
| BaiTiaoHongBao | 白条红包 | 红包（HONG_BAO）|

### 品牌卡与 E卡互斥合并（E_WALMART）

品牌卡（沃尔玛卡）与 E卡不可同时选中，查询/选卡时合并为 `E_WALMART`，沃尔玛卡展示在前。[core:代码分析 QueryVirtualCardService.java 合并逻辑注释]

---

## 礼品卡系统完整卡类型体系

> 礼品卡系统的分类维度：type → style → brandType × subBrandType [来源:礼品卡系统卡类型图 PM提供 2026-06-12]

| type | brandType | subBrandType | 卡种 | 卡中台subTypeId | 是否参与推档位 |
|------|-----------|-------------|------|----------------|-------------|
| 2 | 0 | 0 | 历史京东卡 | — | 否 |
| 3 | 0 | 0 | 京东E卡 | 3 | **是**（E卡路径） |
| 3 | 1 | 0/1/2 | 京品卡/储值赠卡/一次消费券 | — | 否 |
| 3 | 4 | 0 | 品牌储值卡 | — | 否 |
| 3 | 4 | 1 | 超市储值卡 | 1081 | **是**（购物卡路径） |
| 3 | 4 | 2 | 时尚购物卡(品牌购物卡) | 1082 | **是** |
| 3 | 4 | 3 | 外卖卡(京东饭卡) | 1084 | **是** |
| 3 | 4 | 4 | 京东健康卡购物卡 | 1085 | **是** |
| 3 | 4 | 5 | 京东家装卡 | 1086 | **是** |
| 3 | 4 | 6 | 图书购物卡 | 1087 | **是** |
| 3 | 4 | 7 | 健康品牌购物卡 | 1088 | **是** |
| 3 | 4 | 8 | 品牌饭卡 | 1089 | **是**（含代我充/月卡） |
| 3 | 4 | 9 | 跨境卡 | — | 否 |
| 3 | 4 | 10 | 京东员工饭卡 | 1090 | 否 |
| 3 | 4 | 11 | 企业B饭卡 | 1091 | 否 |
| 3 | 3 | 0-3 | 领货码系列 | — | 否 |
| 3 | 5 | 0 | 时珍卡 | — | 否 |
| 3 | 6 | 0/1 | E券系列 | — | 否 |
| 3 | 7 | 0/1/2 | 福粒系列 | — | 否 |
| 3 | 8 | 0 | 超市卡册 | — | 否 |

**卡中台推档位关注范围**：E卡(brandType=0) + brandType=4中的部分卡种（品牌储值卡、跨境卡、员工饭卡、企业B饭卡不参与推档位）[来源:代码分析 + PM确认 2026-06-12]

---

## 对外 JSF 接口总览

> 卡中台对外暴露 6 个 JSF 接口服务。所有接口 hessian 序列化，支持主备机房自动切换；读写分离接口提供 `${cmp.jsf.card.alias}`（读）/ `${cmp.jsf.card.alias.write}`（写）两组别名。[core:代码分析 VirtualCardService.java / VirtualCardQueryService.java；来源:研发文档 04-JSF接口能力.md]

### 1. VirtualCardExportService（非混合结算，老版本，单一卡类型抵扣）

| 方法 | 用途 |
|------|------|
| getVirtualCardByKeys | 按卡号集合查询虚拟卡（下单场景）|
| getVirtualCardByKeysBeforeBind | 绑卡前按卡号查询（YHD有pin，其他渠道无pin）|
| getVirtualCardByPage | 分页查询虚拟卡（返回可用/不可用卡数、可用总金额）|
| bindVirtualCard | 绑定虚拟卡（卡号/卡密）|
| useVirtualCard | 使用虚拟卡（下单扣款）|
| rollBackVirtualCard | 回滚虚拟卡（含赠金回滚、红包回滚、月卡、即买即用充值）|
| checkVirtualCard | 下单前校验礼品卡有效性（可选校验金额）|

### 2. VirtualCardService（混合结算，新版本，E卡+品牌卡+赠金+月卡混合）

| 方法 | 用途 |
|------|------|
| queryVirtualCard | 分页查询虚拟卡（混合结算）|
| selectVirtualCard | 选卡试算（含顺手充、即买即用、月卡代充、总折扣汇总）|
| useVirtualCard | 用卡扣款（含赠金总额、顺手充、即买即用、月卡）|
| batchUseVirtualCard | 批量用卡（多订单 OrderUseCardVO）|
| batchRollbackVirtualCard | 批量回滚（多订单，含预售定金）|

### 3. VirtualCardQueryService（按SKU查询 + 充值推荐）

| 方法 | 用途 |
|------|------|
| queryAllVirtualCardsBySkus | 按SKU列表匹配查询虚拟卡 |
| recommendRechargeInfo | 推荐充值方案（mode=recommend推荐/submitCheck提单校验；返回档位列表、SKU可用卡、混合选卡试算、月卡推荐、实名认证结果）|
| recommendRechargeInfoForGroup | 群组推荐充值 |

### 4. MyVirtualCardService（"我的京东"：汇总/列表/详情/充值/协议/转账）

| 方法 | 用途 |
|------|------|
| queryVirtualCardBaseInfo | 查询虚拟卡汇总（各类卡分组）|
| queryVirtualCardForPage | 分页查询虚拟卡列表 |
| queryVirtualCardRechargeInfo | 查询充值档位信息 |
| queryPropertyDetailById | 查询卡详情（余额/明细）|
| queryPropertyHistoryListForPage | 分页查询历史卡列表 |
| submitRecharge | 提交充值请求（含防重uuid、收礼用户、风控透传）|
| queryUserAgreement / signAgreement | 查询/签署用户协议 |
| applyTransferRecharge | 申请膨胀金转移充值 |
| queryRechargeOrder / queryRechargeOrderForType | 查询充值订单 / 按类型查询 |
| queryCardBalanceByVendor | 按商家 vendorId 批量+pin 查卡余额（适用店铺/直播间会员 tab），出参按 vendorId 聚合、子卡按 memberId [core:代码分析 MyVirtualCardService.java] |
| queryRechargeInfoByVendor | 按商家 vendorId 批量查充值活动+档位（extMap 支持 recommend/needRechargeUrl/channel）[core:代码分析 MyVirtualCardService.java] |

### 5. ClaimFundService（跨境汇款自助认款）

| 方法 | 用途 |
|------|------|
| queryOrderClaimFund | 查询订单维度认领单 |
| queryClaimFundDetail | 查询认领单详情（金额/币种/状态/凭证/汇款公司）|
| createClaimFund | 创建认领单（含防重bizNo、备查ID、凭证截图、订单认款列表）|
| claimXbpCallback | XBP审批结果回调 |

### 6. MyVirtualCardApiService（Color网关适配，入参统一 Map<String,Object>）

| 方法 | 用途 |
|------|------|
| queryVirtualCardBaseInfo | 查询虚拟卡汇总（Color）[core:代码分析 MyVirtualCardApiService.java] |
| queryPropertyDetailById | 查询卡详情（Color）|
| submitRechargeAPI | 提交充值（Color）|
| queryVirtualCardRechargeInfo | 查询充值档位（Color）|
| applyTransferRechargeAPI | 申请膨胀金转充值（Color）|
| queryRechargeOrderForTypeAPI | 按类型查充值订单（Color）|
| checkCustomerOrNotAPI | 检查是否为客户（查CRM）|
| quickOpenMemberCardAPI | 快速开通会员卡 |
| queryCardBalanceByVendorAPI | 按商家批量查卡余额（Color）[core:代码分析 MyVirtualCardApiService.java] |
| queryRechargeInfoByVendorAPI | 按商家批量查充值活动+档位（Color）[core:代码分析 MyVirtualCardApiService.java] |

> 通用设计：所有 Impl 仅做参数转换+异常包装，逻辑委托内部 XxxService；ClaimFund/MyVirtualCard 系列统一 try-catch 返回 SYSTEM_EXCEPTION，VirtualCardService/Export 系列异常由调用方处理；部分接口自动补充 SubAssetSystemParam（joneName/serverIp/platform=3/country=CN）；所有接口透传 uniformBizInfo（国际化语言）。[来源:研发文档 04-JSF接口能力.md]

---

## 外部系统依赖

> 卡中台共依赖 **18 个外部系统**、约 30+ JSF 消费者接口（业务域归并口径）。所有 JSF Consumer 均配置双机房主备容灾。完整接口清单见 `code-context/dev-docs/08-外部系统依赖.md`。[来源:研发文档 08-外部系统依赖.md]
>
> **代码严格计数口径（防低估链路）**：`spring-config-jsf.xml`（唯一 JSF Consumer 声明处）去重后 = **40 个外部 Consumer 接口**，分布在 **23 个独立外部 SDK 根命名空间**。RpcImpl 防腐类 20 个（一个 RpcImpl 常封装同系统 2-3 接口）。"18 个"是业务域视角把同家族多命名空间合表所得（如 giftcard 家族代码里是 3 个独立命名空间 `com.jd.giftcardsoa`/`com.jd.giftcard.soa.promotion`/`com.jd.giftcard.soa.purchase`；红包家族 4 个 `myhongbao`/`hongbao.trade`/`hongbaocube`/`jdt.jdtx.vip.prize`；finance 2 个 asset.account/asset.bill）。两口径并存：业务分组便于阅读，代码计数防"只依赖18个下游"的链路遗漏。[core:代码分析 spring-config-jsf.xml · interface 去重]

### 资产核心系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 礼品卡系统（GiftCard SOA）| GiftCardService / GiftCardOrderService / MyGiftCardService / GiftCardQueryService / GiftCardPromotionService / IStorageRefundService | E卡/京品卡余额管理、下单、查询、绑码、退款转移查询 | JSF（双机房主备）|
| 红包系统（HongBao）| MyHongBaoQueryService / MyHongBaoBalanceService / HongBaoTradeService / HongBaoConsumeService / HongBaoSendService / HongBaoFindService | 红包查询/余额/试算/核销/冲正/转移/规则校验 | JSF |
| 膨胀金/钱包（Shopping Wallet）| BenefitCenterWalletResource / MemberAssetResource / TransEcardResource | 膨胀金列表/统计/档位、转E卡资产查询 | JSF |
| 消费卡平台 CCP | CcpTradeService / CcpQueryService / CcpUserRelationService | 品牌卡（沃尔玛卡）使用/回滚/查询（已降级）| JSF + MQ（用户关系变更）|
| 资产账户系统（Finance Asset）| AssetEntityService / AssetAccountService / TradeAccountQueryService | 月卡账户管理、充值消费/回滚、余额成分（本金/赠金）| JSF |
| 饭卡/月卡系统（MealCard）| MealCardBizJsfService | 信用充值费用、月卡规则查询 | JSF |

### 交易/流程系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 激励中台（SupermarketCard/JGame）| SupermarketCardRechargeService / SupermarketCardRechargeWriteService | 充值活动档位/列表查询、库存预占 | JSF + MQ（allocate.cancel/allocate.update）|
| 礼品卡购卡/充值（GiftCard Purchase）| PurchaseService / SafeCertificationService | 充值下单/反查/支付链接/回滚、实名认证、档位风控 | JSF |
| 礼品卡促销（GiftCard Promotion）| IPromotionService | 膨胀金↔礼品卡映射、营销活动信息 | JSF |
| 台账系统（OrderBank）| OrderQueryResource | 充值订单最终状态确认 | JSF（异步）|
| XBP 审批系统 | TicketService | 创建/查询/搜索审批工单（认款审核）| JSF |
| 备查系统（CollectLost）| CollectImportService | 资金核对、认领单管理 | JSF + MQ（remittance/send.deal.result）|

### 用户/辅助系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 用户服务 | UserResource / UserForOrderExportService / B2bUserInfoQueryService | 实名认证、用户基本信息、B端用户信息 | JSF |
| 营销标签系统 | NewUserTagsExport.batchValidUser | 批量校验用户营销标签（如新人标）| JSF |
| CRM 会员系统 | MemberOpenCardService / CustomerReadService | 会员卡开通/查询、会员等级/客户信息 | JSF |
| AI 算法推理平台 | InferenceService.queryModelPredict | 算法模型预测（推荐充值金额）| JSF |
| 智能问答 AutoBots | AutoBotsService | AI问答请求/结果轮询/工作流 | JSF |
| 白条红包系统 | RedEnvelopeResource | 白条红包余额/列表/详情查询 | JSF |

---

## 容灾与降级

### 双机房主备容灾

所有外部 JSF Consumer 统一通过 `SimpleRetryProxyFactoryBean` 实现主备切换：主机房（masterKey，通常 LF 廊坊）调用失败时自动重试备机房（backKey，通常 MJQ 马驹桥 / HT 华天）。Provider 侧读写分离，提供 `alias`（读）和 `alias.write`（写）两组别名独立路由。[core:代码分析 spring-config-jsf.xml；来源:研发文档 01/08]

### 降级开关（资产维度）

| 开关 | 默认值 | 影响范围 |
|------|--------|---------|
| brandCardSwitch | 1(正常) | 品牌卡相关查询/选卡/用卡全部降级 |
| giftCardSwitch | 1(正常) | 礼品卡相关查询/选卡/用卡全部降级（影响结算流程）|
| mixBrandCardSwitch | 1(正常) | 混合结算模式下品牌卡降级 |
| mixGiftCardSwitch | 1(正常) | 混合结算模式下礼品卡降级 |
| jimDbSwitch | false（boolean，非0/1约定）| true=降级：打开限流、跳过缓存直查DB/RPC（增加下游压力）；默认 false（不降级/关闭）[core:代码分析 MetaData.java setJimDbSwitch 注释"配置为 true 时打开限流，默认关闭"] |

> 降级效果：开关为0时，对应资产类型在查询/选卡/用卡接口返回空或跳过，不影响其他资产类型。[来源:研发文档 09-配置与开关.md]

---

## 全局配置开关（LAF 配置中心，@LafValue 动态热更新）

> 核心配置类 `com.jd.trade.card.service.config.MetaData`。[来源:研发文档 09-配置与开关.md]

### 业务功能开关

| 开关 | 关闭影响 |
|------|---------|
| asyncRechargeOn | 异步充值总开关；关闭后 AsyncRechargeDaemonJob 不执行，待充值订单积压 |
| queryRechargeOrderOn | 关闭后查询充值订单接口返回空 |
| queryShoppingCardRechargeInfoSwitch | 关闭后不查询购物卡充值档位 |
| submitShoppingCardRechargeSwitch | 关闭后充值提交接口拒绝 |
| applyTransferRechargeSwitch | 关闭后膨胀金转充值接口拒绝 |
| recommendShoppingCardRechargeInfoSwitch | 关闭后推荐充值接口返回空 |
| tradeWithHongBaoOn | 关闭后用卡/回滚跳过红包处理 |
| selectMarketingSubAssetOn | 关闭后选卡不计算营销赠金 |
| claimFundRetryOn | 关闭后认款重试 Job 不执行，异常数据不自动修复 |
| xbpAgentOn | 关闭后 XBP AI Agent 询问 Job 不执行 |
| exceptionJobSwitch | 关闭后异常数据监控 Job 不执行 |
| queryRechargeOrderForTypeOn | 默认 true；关闭后按类型查询充值订单关闭 |
| submitCheckRechargeInfoSwitch | 默认 false；控制提单充值是否校验档位 |
| selectGiftCardWithMarketingSubAsset | 默认 false；控制试算营销赠金是否下沉到礼品卡 |
| queryMonthlyCardRechargeInfoSwitch | 默认 true；关闭后月卡充值档位查询关闭 |
| globalRetryOn | 默认 false；全局重试开关 |
| midBuildSwitch | mid 构建开关 |
| groupRecommendRechargeInfoOn / cardMixRecommendForPDPOn | 群组推荐 / PDP 混推开关 |
| 「我的京东」查询开关族 | queryShoppingCard{List/Gift/Hongbao/Expansion/CSKRecharge}Switch、queryHongBaoSwitch、queryRetailHongBao{,Balance,List,Detail,History}Switch、queryBaiTiaoHongBao{,Balance,List,Detail,History}Switch，均默认 true |

> 上列开关默认值以代码 @LafValue 声明为准。[core:代码分析 MetaData.java 多处]

### 阈值/限制参数

| 参数 | 默认值 | 影响 |
|------|--------|------|
| rechargeRetryTimesLimit | 5次 | 超过后充值订单标记 RETRY_FINAL_DONE 终态 |
| rechargeOrderScanPeriod | 60秒 | 超过此时长的中间状态订单被 Worker 捡起 |
| asyncRechargeTaskLockPeriod | 5秒 | 异步充值分布式锁过期时间 |
| exceptionJobStatusPeriod | 60秒 | 异常状态订单监控阈值 |
| exceptionJobLongTimeStayPeriod | 300秒 | 等待状态长时间停留告警阈值 |
| giftCardMaxQuerySize | 20 | 礼品卡单次查询最大返回数 |
| hongbaoBatchSelectSize | 20 | 红包试算单批次数量 |
| syncQueryRetailBalanceTimeout | 500ms | 零售红包余额查询超时（超时返回空）|

### 结构化业务配置（JSON）

> LAF 中以 JSON 下发的结构化配置索引（部分属推卡/推档域，横切价值高）。[core:代码分析 MetaData.java]

walmartVenderId（沃尔玛商家id）、bjBalanceLimitForCardType（各卡种余额下限）、cardTypeGroupConfig、cardTypeBalanceComponentConfig、rechargeActivityConfig、recommendRechargeBizSceneConfigs(+B)、shoppingCardRecommendTouchstoneConfig(+B)、jmjyRelatedConfigForCardTypeMap、defaultShoppingCardRechargeUrlConfigMap、agentConfigSet、xbpConfig、shoppingCard.giftCardSupportCardList/hongbaoOrgList/rechargeInfo.SupportCardList、ecard.rechargeInfo.SupportCardList。

### 分表配置

全局分表 200 张（pin 哈希取模），Worker 扫描表数 200 张；特定 Service 场景分表 2 张。[来源:研发文档 09-配置与开关.md]

---

## 关键 MQ Topic

> 完整清单见 `09-配置与开关.md`。[来源:研发文档 09-配置与开关.md]

**消费**：giftcard.recharge.topic（充值对账成功）、expansion.refund.topic（膨胀金退款）、kaapply.result.topic（KA审核结果）、send.deal.result.topic（备查处理结果）、GiveGift.Receive/Return.topic（赠送收礼/过期退回）、GiftCardRecharge.CallBack.topic（本金到账回调）、RechargeSubmit.rollback.topic（充值下单回滚）、cmp.jmq.ccp.user.relation.topic（CCP用户关系变更）

**生产**：allocate.cancel.topic（取消预占→激励中台）、allocate.update.topic（下单成功→激励中台）、recharge.complete.topic（充值完成通知）、recharge.expired.topic（礼赠过期退回→礼品卡）、recharge.receive.topic（收礼事件→礼品卡）、remittance.topic（创建认领单→备查）、giftcardpromotion.rollback.topic（活动资格回滚→礼品卡）

---

## 全局枚举补充（跨域引用）

> 全局引用的枚举计数与索引，防"卡种/状态/活动类型不全"导致的链路遗漏。明细归各自领域文件，此处只留计数与关键语义。

- **SubPropertyTypeEnum** — 子资产类型，共 **21 个取值**，七元组字段：subTypeId、name、hongbaoOrg（红包体系英文名）、hongbaoOrgFlag（红包体系64位标记）、bizType、cardType、isGiftCard。全量取值见上文「卡类型体系」表。[core:代码分析 SubPropertyTypeEnum.java]
- **RechargeActivityTypeEnum** — 充值活动类型，共 **41 个取值**，覆盖各卡种×充值形态：普通充值/送礼充值/转移充值/信用充值/膨胀金转充/退款赠卡/月卡充值等，多字段元组（活动码、activityId 段、cardType）。明细归 recharge 域。[core:代码分析 RechargeActivityTypeEnum.java]
- **RechargeOrderStatusEnum** — 充值订单状态，共 **26 个取值**，每个带 nextOptSet（下一步可执行操作集）；终态含 RETRY_FINAL_DONE（重试到上限）、RECHARGE_ORDER_COMPLETE（履约完成）。明细归 recharge 域。[core:代码分析 RechargeOrderStatusEnum.java]
- **FundsTypeEnum** — 资金类型，共 **3 个取值**：本金购物卡("1"→SHOPPING_CARD)、赠金("2"→HONG_BAO)、UNKNOWN("-1")。区分「本金」与「赠金」两类资金。[core:代码分析 FundsTypeEnum.java]
- **CardResourceEnum** — 卡资源来源，共 2 个：LPK（礼品卡）、EXPANSION（膨胀金）。[core:代码分析 CardResourceEnum.java]
- **TransactionTypeEnum** — 交易类型，多组正逆向（本金类"1"、消费类"2"、赠金类），含外卖卡系列 101~212 正逆向 + 赠金到账/回收/过期系列，关联 FundsTypeEnum 区分本金/赠金。明细归对应域。[core:代码分析 TransactionTypeEnum.java]
- **TradeEntranceBizEnum** — 结算入口业务场景，共 2 个：JIN_LI（"50"，即买即用-企业锦鲤，需动态改 JSF 超时）、CARD_GROUP（"mealCardGroup"，外卖卡聚合）。[core:代码分析 TradeEntranceBizEnum.java]
- **ReceivedGiftTypeEnum** — 收礼类型：RECEIVE（10，收礼领取）、RETURN（20，收礼过期返还）。[core:代码分析 ReceivedGiftTypeEnum.java]
- **GiftMqBizEnum** — 礼赠 MQ 业务类型（外卖卡/外卖品牌卡 × 充赠/转赠 × 领取/退回）。[core:代码分析 GiftMqBizEnum.java]

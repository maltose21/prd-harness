# Core 知识：卡中台全局

> 来源：virtual-card-sdk 代码分析 + 研发文档。本文件为代码真相层。
> 最后更新：2026-12-08（代码快照 872c5a57a6a189fc1af74974635ebdd4bd82347e，2026-11-18；本次应用详见 docs/knowledge-updates/2026-12-07/realprd-applied.md）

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

**rollBackVirtualCard 参数与路由（2026-12 变更）**：可执行校验只保留 param、pin 非空；`virtualCardAmount/originId/orgId/giftCardType` 的非空校验已移除，`giftCardType=null` 默认路由 giftCard。`RollBackVirtualCardParameter` 新增 `extMap` 并传入 `RollbackCardParam`。export 注释仍写 orgId 必填，与执行代码不一致，以可执行校验为准；缺失金额/来源/机构仍可能影响旧分支下游，不能解释为所有场景均可安全缺省。[core:代码分析 2026-12 RollbackCardServiceImpl.java:22-51、RollBackVirtualCardParameter.java:20-27,58-62,169-174、RollbackCardGCAServiceImpl.java:111-116，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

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
| quickOpenMemberCardAPI | 快速开通会员卡。2026-11 行为重构（对外契约 Result<Boolean> 与 Color 入参形态不变）：前置调用户服务查用户 flagInfo，失败/空标终止开卡返回 FAIL『查询用户信息失败』（防权益误发）→ 强制覆盖 collectRightFlag=true（即使上游已传）→ 改调 CRM 批量开卡 batchOpenMemberCard（旧为单卡 quickOpenMemberCard）→ 按 brandId 从 bindResultMap 拆明细映射结果：null/整体 failure→FAIL、明细缺失→FAIL『批量开卡结果明细缺失』、CrmResult.SUCCESS→SUCCESS、否则 FAIL 透传明细 msg。[core:代码分析 MyVirtualCardApiServiceImpl.java:258-326,416 2026-11] |
| queryCardBalanceByVendorAPI | 按商家批量查卡余额（Color）[core:代码分析 MyVirtualCardApiService.java] |
| queryRechargeInfoByVendorAPI | 按商家批量查充值活动+档位（Color）[core:代码分析 MyVirtualCardApiService.java] |

> 通用设计：所有 Impl 仅做参数转换+异常包装，逻辑委托内部 XxxService（2026-11 例外：MyVirtualCardApiServiceImpl 的 quickOpenMemberCardAPI 直接注入 RPC 调用，见该行注）；ClaimFund/MyVirtualCard 系列统一 try-catch 返回 SYSTEM_EXCEPTION，VirtualCardService/Export 系列异常由调用方处理；部分接口自动补充 SubAssetSystemParam（joneName/serverIp/platform=3/country=CN）；所有接口透传 uniformBizInfo（国际化语言）。[来源:研发文档 04-JSF接口能力.md]

---

## 外部系统依赖

> 卡中台共依赖 **19 个外部系统**（2026-11 新增人群平台后口径，原 18 个）、约 30+ JSF 消费者接口（业务域归并口径）。所有 JSF Consumer 均配置双机房主备容灾（例外：人群平台单个同步消费者，见下表注）。完整接口清单见 `code-context/dev-docs/08-外部系统依赖.md`。[来源:研发文档 08-外部系统依赖.md + core:代码分析 2026-11]
>
> **代码严格计数口径（防低估链路）**：`spring-config-jsf.xml`（唯一 JSF Consumer 声明处）去重后 = **41 个外部 Consumer 接口**（2026-11 由 40→41，唯一增量为人群平台 RuleMatchService），分布在 **24 个独立外部 SDK 根命名空间**（新增 com.jd.label.match 家族）。RpcImpl 防腐类 **23 个**（本次 +1 RuleMatchServiceRpcImpl；⚠️ 此前文档写 20 与代码实测不符，20→22 的漂移发生在本次 diff 之前，文档计数与代码实测存在偏差，以代码实测为准）。"19 个"是业务域视角把同家族多命名空间合表所得（如 giftcard 家族代码里是 3 个独立命名空间 `com.jd.giftcardsoa`/`com.jd.giftcard.soa.promotion`/`com.jd.giftcard.soa.purchase`；红包家族 4 个 `myhongbao`/`hongbao.trade`/`hongbaocube`/`jdt.jdtx.vip.prize`；finance 2 个 asset.account/asset.bill）。两口径并存：业务分组便于阅读，代码计数防"只依赖19个下游"的链路遗漏。[core:代码分析 spring-config-jsf.xml · interface 去重 2026-11]

### 资产核心系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 礼品卡系统（GiftCard SOA）| GiftCardService / GiftCardOrderService / MyGiftCardService / GiftCardQueryService / GiftCardPromotionService / IStorageRefundService | E卡/京品卡余额管理、下单、查询、绑码、退款转移查询 | JSF（双机房主备）|
| 红包系统（HongBao）| MyHongBaoQueryService / MyHongBaoBalanceService / HongBaoTradeService / HongBaoConsumeService / HongBaoSendService / HongBaoFindService | 红包查询/余额/试算/核销/冲正/转移/规则校验；2026-12 新增交易与发放两路按订单回滚 | JSF |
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
| 人群平台（Label Match）| RuleMatchService.queryCrowdMatchInfo | 人群池匹配（2026-11 新增，接入推荐链路档位过滤）：入参 {pin, domain=9, sourceCode="63192", crowdPoolIdList(去重非空)}，下游 code=200 且 ruleResultMap 中 pass=1 才算命中，缺失/false/异常统一按未命中或 SYSTEM_RPC 失败返回。**未走双机房容灾**（单个同步消费者，由 service 线程池提交异步任务，timeout=0，生产 alias=label-match-service-rh）[core:代码分析 pom.xml:34-40, spring-config-jsf.xml:348-353, RuleMatchServiceRpcImpl.java:54-84 2026-11] |

---

## 容灾与降级

### 双机房主备容灾

所有外部 JSF Consumer 统一通过 `SimpleRetryProxyFactoryBean` 实现主备切换：主机房（masterKey，通常 LF 廊坊）调用失败时自动重试备机房（backKey，通常 MJQ 马驹桥 / HT 华天）。Provider 侧读写分离，提供 `alias`（读）和 `alias.write`（写）两组别名独立路由。**例外（2026-11）**：人群平台 ruleMatchService 为单个同步 consumer，未走 SimpleRetryProxyFactoryBean 双机房容灾（注释明确『使用单个同步消费者，由 service 线程池提交异步任务』）。[core:代码分析 spring-config-jsf.xml:348-353 2026-11；来源:研发文档 01/08]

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
| queryRechargeInfoParallelRiskSwitch | false | 充值活动查询全局并行风控开关（2026-11 新增）：true 时充值活动查询走串/并行风控编排器（startRiskControl/completeRiskControl/cancelRiskControl），明细归 shop-display/recharge 域 [core:代码分析 MetaData.java:238-240 2026-11] |
| ecard_jmjy_uplift_multiselect_enable | true | E卡即买即用 jmjy2 crowd 三元组多选总开关（2026-11 新增），明细归 recommendation 域 [core:代码分析 MetaData.java:276-279 2026-11] |
| uservo.frequency.tag.key | "2241935" | 周期频次营销标签 tag key（2026-11 新增），value 格式 "3;0,7;0,15;2,30;5,60;8"，明细归 recommendation 域 [core:代码分析 MetaData.java:565-568 2026-11] |

### 结构化业务配置（JSON）

> LAF 中以 JSON 下发的结构化配置索引（部分属推卡/推档域，横切价值高）。[core:代码分析 MetaData.java]

walmartVenderId（沃尔玛商家id）、bjBalanceLimitForCardType（各卡种余额下限）、cardTypeGroupConfig、cardTypeBalanceComponentConfig、rechargeActivityConfig、recommendRechargeBizSceneConfigs(+B)、shoppingCardRecommendTouchstoneConfig(+B)、jmjyRelatedConfigForCardTypeMap、defaultShoppingCardRechargeUrlConfigMap、agentConfigSet、xbpConfig、shoppingCard.giftCardSupportCardList/hongbaoOrgList/rechargeInfo.SupportCardList、ecard.rechargeInfo.SupportCardList。2026-11 新增 2 个 JSON 结构化配置：**monthlyUsageStoreWaveAddrCalcConfig**（月卡按门店×波次×地址计次灰度：globalEnable 全局开关 + bizTagSet 场景标白名单，计次细节归月卡域）、**shoppingCardRechargeCrowdPoolMap**（JSON Map<活动类型码, List<人群池ID>>，默认空 Map 不发起人群查询；配置后按场景 needQueryCrowdPool=true 提交异步人群池查询，1000ms 上限汇合，失败/超时写空 Map 按未命中处理——注意：已提交查询但结果为空时上层将该场景判为『获取人群池结果流程异常』提前终止推荐，只有未提交查询才按未命中继续；明细归 recommendation 域）。[core:代码分析 MetaData.java:537-549,1426-1432 2026-11]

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
- **RechargeActivityTypeEnum** — 充值活动类型，共 **42 个取值**（2026-11 由 41→42，新增 CASHBOX_MARKET_RECHARGE『小金库充超市卡』：positionCode=17, actCode=5, cardTypeCode=1, orderTypeCode=16, orderChannel="SUPER_MARKET_XJK", orderBusiness="7", cardType="1081", riskSceneType=1, businessType=7, 支持操作=预占/取消预占/下单/获取URL/发更新消息；ExportRechargeActivityTypeEnum 同步镜像；仓内除枚举定义外无其他 Java 引用，活动类型经配置/DUCC 路由），覆盖各卡种×充值形态：普通充值/送礼充值/转移充值/信用充值/膨胀金转充/退款赠卡/月卡充值等，多字段元组（positionCode 激励position、actCode 玩法类型、cardTypeCode、orderTypeCode 礼品卡RechargeType）。明细归 recharge 域 §10。[core:代码分析 RechargeActivityTypeEnum.java:310-316, ExportRechargeActivityTypeEnum.java:43 2026-11]
- **RechargeOrderStatusEnum** — 充值订单状态，共 **26 个取值**，每个带 nextOptSet（下一步可执行操作集）；终态含 RETRY_FINAL_DONE（重试到上限）、RECHARGE_ORDER_COMPLETE（履约完成）。明细归 recharge 域。[core:代码分析 RechargeOrderStatusEnum.java]
- **FundsTypeEnum** — 资金类型，共 **3 个取值**：本金购物卡("1"→SHOPPING_CARD)、赠金("2"→HONG_BAO)、UNKNOWN("-1")。区分「本金」与「赠金」两类资金。[core:代码分析 FundsTypeEnum.java]
- **CardResourceEnum** — 卡资源来源，共 2 个：LPK（礼品卡）、EXPANSION（膨胀金）。[core:代码分析 CardResourceEnum.java]
- **TransactionTypeEnum** — 交易类型，多组正逆向（本金类"1"、消费类"2"、赠金类），含外卖卡系列 101~212 正逆向 + 赠金到账/回收/过期系列，关联 FundsTypeEnum 区分本金/赠金。明细归对应域。[core:代码分析 TransactionTypeEnum.java]
- **TradeEntranceBizEnum** — 结算入口业务场景，共 2 个：JIN_LI（"50"，即买即用-企业锦鲤，需动态改 JSF 超时）、CARD_GROUP（"mealCardGroup"，外卖卡聚合）。[core:代码分析 TradeEntranceBizEnum.java]
- **ReceivedGiftTypeEnum** — 收礼类型：RECEIVE（10，收礼领取）、RETURN（20，收礼过期返还）。[core:代码分析 ReceivedGiftTypeEnum.java]
- **GiftMqBizEnum** — 礼赠 MQ 业务类型（外卖卡/外卖品牌卡 × 充赠/转赠 × 领取/退回）。[core:代码分析 GiftMqBizEnum.java]
- **QueryTypeEnum / GiftQueryTypeEnum** — 2026-11 新增 9/-9 两个查询类型：『所有可用/不可用大促卡分页』（adapters=[GIFT_CARD]，镜像枚举同路由 QueryGiftCardStrategy）。[core:代码分析 QueryTypeEnum.java:38-40, GiftQueryTypeEnum.java:28-30 2026-11]
- **VirtualCardResultEnum** — 2026-11 新增楼层码 XCARD("xcard","大促 E 卡")；配套 Constants.OPEN_XCARD_FLOOR="openXcardFloor" 楼层切量标：选卡分组时 E 卡族（brandType∈{0,1,2,5}）中 brandType=1 且 subBrandType=3 的卡，bizTags 含该标时归入 XCARD 楼层、不含时归 E 楼层（『卡的楼层归属仍为 XCARD』——卡自身楼层标与返回楼层是两层语义）。明细归 shop-display/settlement 域。[core:代码分析 VirtualCardResultEnum.java:20, Constants.java:355-360, SelectGiftCardStrategy.java:1838-1845 2026-11]
- **CrossGroupDedupRuleEnum** — 2026-11 新增：跨分堆同卡种择一规则 MIN/MAX/RANDOM（RANDOM 结果不可复现；配置字段注释只写 MIN/MAX 但值域以枚举为准）。归 recommendation 域。[core:代码分析 CrossGroupDedupRuleEnum.java:19-42 2026-11]

---

## 2026-11 横切机制补充（明细归对应域）

> 本节只留全局级一句话事实与指向，子域细节不复制展开（global 是横切文档）。[core:代码分析 2026-11]

- **充值档位计算版本族扩容**：目标快照静态注册表为 {0-10,12-19,21-26,101,102}，V20 迁出静态表为独立 Spring bean EcardJmjyV20Service。2026-12 新增 V25（正赠金或 type=3 算法档，保留顺序/金额）与 V26（月卡升档：候选集外独立排序取赠金比例第二小，候选为空返回空，按候选归属执行双守门）；V10/V13 原语义不变。动态档位含版本化精度规则（V22 图书卡本金向上取整到元/V23 健康卡到十元/V24 超市卡四舍五入到元；E卡即买即用场景 calculateVersion 被无条件强制改写为 20 走 V20 本地决策，该场景 DUCC 配的其他计算版本不再生效；V20 贴边/上浮档赠金=round(本金×rate,1) 保留 1 位小数，与动态档位整元赠金是两条并行精度规则）。明细归 recommendation/recharge 域；静态注册不证明 V25/V26 已在运行配置启用。[core:代码分析 RechargeInfoCalculateMethodHelper.java:161-167,570-579,1237-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e；CommonRechargeInfoServiceImpl.java:3374, EcardJmjyV20Service.java:696-730 2026-11]
- **档位对象 RechargePriceInfo 新增 6 字段**：rechargeUpliftRatio（本金上浮百分数）、realNameStrategy（null/0 不限/1 已实名/2 明确未实名）、strategyId（档位实验策略值，非空白须与活动 touchstoneParamValue 相等）、tierCustomerType（仅 13 要求命中人群池）、tierCrowdPoolId；rechargePriceType 新增 4=算法查询准入·固定金额推荐档位（DYNAMIC_FIXED_AMOUNT_GIFT_TYPE=4）与 5=上浮档类型（UP_PRICE_TYPE，2/3/5 型档位一并作为入参本赠金的覆盖模板）。明细归 recommendation 域。[core:代码分析 RechargePriceInfo.java:150-164, Constants.java:258,302 2026-11]
- **JmjyUpliftConstants + crowd 三元组多选**：E卡即买即用 jmjy2 上浮策略常量体系（memberType=5 上浮、userType 1 新/2 老、fundStrategy fixed/crowd、哨兵值 15次/4单=『及以上』、排序 upGiveRate 升序→rate 升序→ruleId 升序取最小返点）+ crowd 三元组（frequencyPeriod/frequencyCount/historyOrderNo）多选总开关；批量新人校验固定追加 historyOrderNo=1/2/3/4 四条打标查询（『当前第N单』命中的数据来源，historyOrderNo=0/默认仍判 isNew）。明细归 recommendation 域。[core:代码分析 JmjyUpliftConstants.java:21-161, CommonRechargeInfoServiceImpl.java:3841-3900 2026-11]
- **推荐场景配置 DUCC JSON 新增 9 字段 + 试金石实验配置**：RecommendRechargeBizSceneConfig 新增混合结算抵扣口径/跨分堆同卡种择一/最小赠金/人群池查询/并行风控透传/试金石流量层过滤/订单列表推荐 SKU 上限/文案-icon-链接模板 9 字段；活动三标结构（calWithTargetVersion/needQueryAlgorithmRechargeInfo/needValidNewUser，缺省 false）；订单列表推荐配套功能标/回填 key 组（cardRecommend*/rechargeRecommend*，{brandId}/{brandName} 模板渲染写入 extMap）。明细归 recommendation 域。[core:代码分析 RecommendRechargeBizSceneConfig.java:75,206-251, ExpKeyConstants.java:358-398 2026-11]
- **充值活动查询风控编排器**：由单入口 checkAndEraseGift 重构为三段编排 startRiskControl（查询前分叉）/completeRiskControl（查询后汇合）/cancelRiskControl（异常取消）；优先级 extMap 跳过标 > 功能标或全局开关并行 > 默认串行；风控异常/不明确一律 fail-open 不改活动结果，仅下游明确 false 才抹除赠金；旧入口保留（vendor 查询调用方维持串行时序）。明细归 shop-display §17.4/recharge 域。[core:代码分析 RechargeRiskHelper.java:82-218 2026-11]
- **API 基类业务日志（BizLogger）钩子机制**：AbstractApiService.execute() 的 finally 块统一调用新增钩子 doBizLog(param,result)（默认空实现，子类覆写；成功与异常路径均记录，BizLoggerContext.success 字段区分成败）；AbstractApiProcessService 提供静态 doBizLog 工具；UseVirtualCardService 首个接入（场景标『混合结算用卡』，记录用卡数量/商品数量），其入参校验由 useVirtualCards 非空(null) 收紧为非空集合（空列表现在被拒绝）。[core:代码分析 AbstractApiService.java:35-36,74,104-112, UseVirtualCardService.java:43-47,146-163 2026-11]
- **月卡次数明细 key 常量**：MonthlyUsedDetailKey 新增 DiscountVo.monthlyUsedDetailMap 固定 key 与计次模式常量（STORE_WAVE_ADDR/VENDER 两模式、WEEKLY 切量标），仅 grayTag=3 命中且维度完整时下发。明细归月卡域。[core:代码分析 MonthlyUsedDetailKey.java 2026-11]
- **外部 SDK 版本（目标快照 872c5a57a6a1）**：历史增量包括 user-base-export 2.4.6→2.5.4、giftcard.soa.public-client 3.2.16→3.2.24、promotion-client 0.0.78→0.0.90、gifts-sdk-outer 1.2.6→1.4.4、purchase-client 0.0.73→0.0.78-riskParam；目标 pom 当前为 `giftcard.export.sdk-finalprice=1.0.6-SNAPSHOT`、`giftcard.soa.order-client=3.1.60-SNAPSHOT`（旧快照为 3.1.59）、`hongbao-cube-client=1.25-rollback-SNAPSHOT`、`hongbao-trade-client=2.3.5-rollback-SNAPSHOT`，`virtual-card-sdk-export` 自身及 dao/manager/rpc/server/service 模块引用统一为 **1.3.21**。jmjy2 rule 透传字段实际依赖 promotion-client 0.0.90；只记录版本，不从版本号推断外部行为。[core:代码分析 2026-12 pom.xml:103-106,281-284,488-491、virtual-card-sdk-rpc/pom.xml:26-34、virtual-card-sdk-export/pom.xml:6-9、virtual-card-sdk-dao/pom.xml:14-17、virtual-card-sdk-manager/pom.xml:14-17、virtual-card-sdk-server/pom.xml:93-96、virtual-card-sdk-service/pom.xml:16-19,36-39，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **LAF/DUCC 接入点切换**：由测试环境 ucc://jdos_card-1@…test.ducc.jd.local 切换为生产 ducc.jd.local 命名空间 card_center profile production，配置读取来源实质变更（影响配置是否生效的判断基准）。[core:代码分析 spring-config-ducc.xml:14 2026-11]
- **月卡一单回本功能标**：defaultSelectMonthlyStepWhenCoverFee——命中且月卡即买即用可一单回本（giftAmountCanCoverRechargeFee=true）时忽略 DUCC defaultSelectMonthlyRechargePrice 开关、主动将全部月卡充值档位纳入勾选试算。明细归月卡域。[core:代码分析 ExpKeyConstants.java:249, CommonRechargeInfoServiceImpl.java:2436-2437 2026-11]

## 2026-12 横切机制补充（明细归 settlement）

- **单卡回滚灰度/非灰度双路径**：`RollBackVirtualCardParameter.extMap grayTag=1` 时优先并行提交五路——礼品卡订单 unDoSubmit、红包交易按订单回滚、月卡资产 accReverse、促销 token 回滚、红包发放按订单回滚；逐路 future.get 最长 1000ms，任一空结果/失败/异常/超时使整体 flag=false。grayTag 非1仍走 doLegacyRollback 旧 YHD/非 YHD 与组合路径，旧四路不删除。静态代码不证明灰度已开启。[core:代码分析 2026-12 ExpKeyConstants.java:354、Constants.java:44、RollbackCardGCAServiceImpl.java:125-140,240-309，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **灰度协议与幂等字段**：礼品卡订单回滚 giftCardAmount 固定 BigDecimal.ONE，不是入参金额或真实回滚本金；rfType=301、rfId=301_订单号保持稳定。授权账户仅复制 authPin，不复制 authCode；红包交易内部 DTO uuid 虽填订单号，但 RPC 下游请求只写 pin/orderId，未读取 uuid。[core:代码分析 2026-12 Constants.java:44-50、RollbackCardGCAServiceImpl.java:312-357、HongBaoTradeServiceRpcImpl.java:131-150，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **红包按订单回滚成功口径**：交易侧新增 `rollbackForOrder→rollbackHongBaoForUseFail`，success=true 或 resultCode=318 成功；318 是 final List 固定值而非当前可执行 DUCC 配置，其下游业务含义待证。发放侧新增 `rollbackForOrder→batchRollbackHongBaoForUseFail`，rollbackType=0，仅 success=true 成功。两路空/非成功为 FAIL，异常为 SYSTEM_EXCEPTION；接口注释和发放日志中的 DUCC 白名单不能覆盖实现。[core:代码分析 2026-12 IHongBaoTradeServiceRpc.java:19-27、HongBaoTradeServiceRpcImpl.java:68-80,131-150、IHongBaoSendServiceRpc.java:29-36、HongBaoSendRpcImplRpc.java:45-54,124-147，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

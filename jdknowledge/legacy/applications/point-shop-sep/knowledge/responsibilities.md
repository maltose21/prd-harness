# point-shop-sep 职责边界（积分商城SEP·积分市场/通兑适配）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/23-point_shop_sep.md（代码逐类核实，每条带 file:line）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/JSF Facade）。
> 表外仓：`git@coding.jd.com:point-shop/sep.git`（point-shop 组，非京豆核心组 jd-sep）；groupId `com.jd.sep`（SEP=积分商城）。

## 一句话定位

积分商城（SEP）的"积分市场（通兑）服务 + 外部积分体系适配防腐层"：核心提供**事业群积分与集团积分按汇率双向兑换（通兑）**，并通过策略模式适配多种积分提供方（其中 POINTS=积分中台/京豆 是最主要的一种），对外屏蔽京豆等底层积分系统的协议差异。**本仓是京豆的下游消费者，不承载京豆核心记账逻辑。** [arch-analysis §1]

## Source of Truth

| 维度 | SoT 归属 | 说明 |
|------|---------|------|
| 京豆余额 / 京豆账户 | **不持有**（jifen-soa / marketingbeans） | 本仓经 JSF 调京豆中台 balanceBeans/detailBeans 查询，只消费不记账 |
| 京豆过期 / 分桶 | **不持有**（marketingbeans） | 经 queryUserBeanExpireDetail 查过期，不计算过期 |
| 通兑单 ScoreExchange | **point-shop-sep** | 本仓自有库，记录每笔事业群↔集团兑换 [ScoreExchangeManagerImpl.java:275-305] |
| 本地通兑积分流水 UserScoreFlow | **point-shop-sep** | 通兑成功后落本地台账 [ScoreExchangeManagerImpl.java:319-344] |
| 积分池 ScorePool / 事业群 BusinessPartner / 积分渠道 ScoreChannel | **point-shop-sep** | 通兑配置主数据 [ScorePoolManagerImpl.java, BusinessPartnerManagerImpl.java] |

> 定性：**消费京豆，不持有京豆余额/账户/过期 SoT；自身 SoT 为通兑订单、本地通兑流水、积分池/事业群配置。** 所有京豆操作经 `com.jd.jpos.jingbean.rpc.jsf.*` 客户端 jar 走 JSF 调京豆中台。[arch-analysis §7,§10]

## 做什么（职责清单）

- **积分通兑（同步）**：事业群积分 → 集团积分按汇率兑换，先验余额→再风控→先扣事业群、后给集团加。[ScoreExchangeServiceImpl.exchangeOperate:89-139 / ScoreExchangeManagerImpl.exchangeOperate:59-89；BR-PSS-01~06]
- **积分通兑（异步/延迟单）**：疑似风险单延迟 1 天后由定时任务（按 businessType 捞延迟单）补处理。[ScoreExchangeServiceImpl.exchangeOperateAsync:146-178；BR-PSS-07/08]
- **京豆/积分中台适配（防腐层核心）**：经 JingBeanJsfFacade 调京豆增（incomeBeans）/减（consumeBeans）/查余额（balanceBeans）/查明细（detailBeans）/回滚（rollbackeBeans）/查过期（queryUserBeanExpireDetail）/建池（createActivityRule）。[PointsScoreSupplier.java:57-763；BR-PSS-11~23]
- **多渠道积分操作统一入口（新版）**：按 supplierName+param 类型路由到 POINTS/HTTP/JSF/CRM/WANJIA 五种提供方。[ScoreSupplierServiceImpl.java:38-224]
- **积分回滚（全量 / 部分）**：按租户配置走京豆全量回滚（rollbackeBeans）或部分扣回（消费返利退单，仅白名单租户组）。[PointsScoreSupplier.rollBackScore:344-393 / incomeRollBackScore:401-465 / consumeRollBackScore:473-510；BR-PSS-14~18]
- **积分池管理**：为事业群创建/修改积分池（汇率/存量/新增），操作全留痕。[ScorePoolManagerImpl.java:37-178；京豆侧建池 PointsScoreSupplier.createScorePool:109-135；BR-PSS-24/26]
- **用户积分查询（余额/明细/过期）**：转调京豆 balanceBeans/detailBeans/queryUserBeanExpireDetail。[PointsScoreSupplier.queryUserScore:160-189 / queryUserScoreDetail:222-257 / queryUserExpireScore:191-220；BR-PSS-19]
- **积分冻结查询**：查冻结余额与冻结流水（调 jpoints-frozen 冻结中台）。[JpointsFrozenSupplier.java:39-146；BR-PSS-28/29]
- **风控校验**：通兑调 sep-score-api 风控服务，按等级（NORMAL/WHITE/SUSPECTED/RISK）分流。[ScoreExchangeServiceImpl.exchangeOperateRisk:296-333；BR-PSS-07]
- **事业群管理**：维护事业群信息（积分渠道绑定、兑换类型），partnerBusinessType 不可变。[BusinessPartnerManagerImpl.java:28-113；BR-PSS-25]
- **本地通兑流水台账**：通兑成功后落本地积分流水（兑入/兑出/汇率/事业群分值/集团分值）。[ScoreExchangeManagerImpl.addUserScoreFlow:319-344；BR-PSS-27]
- **外部用户登录态/店铺数据权限验证**：适配商羚等外部系统。[OutUserStatusRpcServiceImpl.java:28-62；BR-PSS-30]
- **兑鸥对外通兑 HTTP 网关**：export-web 接收外部 HTTP，转调通兑 JSF。[export ScoreExchangeServiceImpl.exchangeScore:26-53]
- **用户积分统计（数据中心维度）**：按 eventDate 统计集团维度积分汇总+持有人数。[UserScoreProviderServiceImpl.queryStatScoreDataBeforeEventDate:145-178]

## 不做什么（边界）

- **不做京豆账户记账/过期计算/分桶 FIFO**：京豆核心账务在 jifen-soa / marketingbeans；本仓仅作协议适配、通兑编排、本地通兑流水留痕。[arch-analysis §7 定性]
- **不持有京豆余额/明细/过期数据**：均经 JSF 实时查京豆中台。
- **不做非京豆积分提供方的核心逻辑**：CRM/WANJIA/HTTP/JSF 四类 ScoreSupplier 仅做路由适配，其底层系统逻辑不在本仓。[ScoreSupplierEnum.java:14-19]
- **老版普通豆 HTTP 适配（JingBeanAdapterImpl / ScoreOperateController）已 @Deprecated**：被新版 ScoreSupplier 体系取代，幂等性弱（SN=pin_时间戳）。[BR-PSS-32/33]

## 在组织中的位置

- **上游（调本仓）**：积分商城 Man/Shop/Client/Soa/Worker/JMQ/数据中心（经 sep-score-market-soa 6 个 Provider，JSF）；外部接入方（经 sep-export-web HTTP 兑鸥对外通兑）；积分商城/外部接入方（经 sep-external-adapter 的 ScoreSupplierService/OutUserStatusRpcService/FrozenSupplierService）。[arch-analysis §7 谁调我]
- **下游（本仓调）**：**积分中台/京豆中台**（JingBeanJsfFacade 增/减/查/回滚、ActivityRuleJsfFacade 建池、JingBeanExpireQueryJsfFacade 查过期，JSF）；**jpoints-frozen 冻结中台**（查冻结，JSF）；**商羚**（MiniUserExport/RetailShopServiceJsf/AuthorityServiceJsf 登录态/店铺/数据权限，JSF）；**sep-score-api**（风控 SepRiskRuleService，JSF）；**sep-internal-api**（TaskDispatcher 任务调度，JSF）。[arch-analysis §7 我调谁]

## 与京豆的关系定性

本仓全程作为**京豆下游消费者**，经京豆中台客户端 jar JSF 调用。可作为"京豆对外被集成（B 端调用方）"场景的代码实证：使用京豆的 incomeBeans/consumeBeans/balanceBeans/detailBeans/rollbackeBeans/queryUserBeanExpireDetail/createActivityRule 七类能力，依赖京豆的幂等（sn/REPEAT 码）、签名（MD5）、多租户别名、营销豆/普通豆（isMarketing）区分、权限位等契约。其内部通兑/积分池/事业群规则**不混入京豆 Core 业务规则**；仅 BR-PSS-11~23（京豆调用契约相关）可作为"京豆对外契约的消费侧佐证"交叉引用。[arch-analysis §10]

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md（本仓无 MQ）
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md

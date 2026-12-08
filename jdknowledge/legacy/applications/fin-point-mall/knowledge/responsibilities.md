# fin-point-mall 职责边界（金融积分商城兑换订单服务）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/22-fin_point_mall.md + 源码 file:line 核验（~/jd-repos/fin-point-mall）。
> 本应用为「代码真相」，保留代码级标识符（类名/服务名/枚举/表名）作为内部验证证据。
> 京豆消费侧下游：本仓通过积分中台京豆 JSF 扣减/回滚京豆，不自管京豆台账。

## 一句话定位

金融积分商城兑换订单全生命周期服务：用户用积分（含京豆）兑换商品/优惠券/券包/各类权益，
负责提交兑换（8 步分布式事务编排）、取消兑换（6 步补偿回滚）、16 步前置校验责任链、
按商品类型路由 10 类权益发放、库存缓存先行 + 定时 Job 异步落库、双维度限购，
并监听 ERP 实物订单取消/完成/退款/出库/对账/权益过期消息驱动状态流转。
SEP 积分兑换平台新版重构（DDD 分层 + Saga）。[arch-analysis §1]

## Source of Truth

| 维度 | SoT 归属 | 说明 |
|------|---------|------|
| 兑换订单（主单/状态/积分数量） | fin-point-mall | fin_exchange_order（init.sql:1-47）|
| 兑换订单支付/积分扣减状态 | fin-point-mall | fin_exchange_order_pay（init.sql:159-182）|
| 兑换限购计数 | fin-point-mall | fin_exchange_order_limit（init.sql:50-66）|
| 兑换库存缓存/库存日志 | fin-point-mall | JIMDB 缓存 + fin_exchange_order_log（init.sql:69-90）|
| **京豆余额/账户/有效期/分桶** | **不持有（消费方）** | 经积分中台京豆 JSF 扣减/回滚，台账 SoT 在 jifen-soa/marketingbeans |

> 本应用是京豆**消费方**，不持有京豆余额/账户 SoT；自身 SoT 为兑换订单/积分扣减状态/限购/库存缓存。
> 京豆扣减/回滚的实际通道为 PointGateway → JingBeanJsfFacade.consumeBeans/rollbackeBeans（PointGatewayImpl.java:107,148；接口 PointGateway.java:13-30）。

## 做什么（职责清单）

- **兑换提交（8 步分布式事务编排）**：创建订单→扣库存缓存→扣限购次数→扣积分→加促销 token→发权益→删促销 token→更新结果；整体异步补偿。SagaStateMachineFactory.java:111-133；入口 ExchangeOrderDomainService.java:56-114。[BR-FPM-01]
- **兑换取消（6 步补偿回滚）**：更新为取消中→取消权益→回滚积分→回滚限购→回滚库存缓存→更新为已取消；每步 Retry。SagaStateMachineFactory.java:135-153；入口 ExchangeOrderDomainService.java:118-146。[BR-FPM-02]
- **16 步前置校验责任链**：参数→限流→防重复提交→店铺→区域黑名单→活动→活动商品→幂等→用户→商品→运费→库存→兑换限制→积分余额→混合支付→权益预检。ExchangeOrderCheckChainFactory.java:32-82。[BR-FPM-04]
- **多类型权益发放（策略工厂路由）**：按商品类型取对应 Handler 发放/取消/补偿/预校验。RightsHandlerFactory.java:22-39；RightsServiceImpl.java:44-66。[BR-FPM-27]
- **库存缓存先行 + 定时 Job 异步落库**：提交只扣缓存，SyncStockJob 分库分片扫描日志按 activityWareId 聚合增减、Saga 落库。SyncStockJob.java:78-335。[BR-FPM-03/32/33]
- **库存分片（应对秒杀高并发）**：按 activityWareId 是否 needSlice 走分片预占/普通预占。StockCheckHandler.java:64-80。[BR-FPM-30]
- **双维度兑换限购**：活动商品级 + 活动级，JIMDB 缓存计数 + DB 备份。ExchangeLimitCheckHandler.java:60-103。[BR-FPM-23/24]
- **积分（含京豆）扣减/回滚编排**：扣减 DeductUserPointActionImpl.java:38-66；补偿含异常反查再回滚 :69-118；取消回滚 RollbackUserPointActionImpl；ERP 退款回滚特殊链路 PointServiceImpl.java:57-100。[BR-FPM-08/09/14]
- **ERP 订单生命周期 MQ 监听**：7 个 JMQ Listener（取消/完成/退款/POP 出库/自营出库/对账/权益过期）。app/exchange/listener/。[BR-FPM-41/42/43]
- **混合支付校验（不支持 0 元单）**：ERP 非零元单应付=商品价+运费+税费−券−PLUS 减免，≤0 抛错。MixPayCheckHandler.java:80-124。[BR-FPM-25/26]
- **订单查询（ES+DB）**：ExchangeOrderQueryApiImpl / ShopExchangeOrderQueryApiImpl / ExchangeOrderEsQueryService / ExchangeOrderLogQueryApiImpl。[arch-analysis §3.11]
- **27 种兑换商品类型支持**（code 最大值 30，4/5/9 跳号）：ExchangeWareTypeEnum.java:11-61，含京豆 JING_BEAN=18。[BR-FPM-38/39]

## 不做什么（边界）

- **不自管京豆台账**：不做京豆余额计算、发放台账、过期、分桶、逆向退豆落账（委托积分中台京豆 JSF / jifen-soa / marketingbeans）。
- **不定义京豆有效期/分桶规则**：京豆有效期、营销豆 5 桶、年度 FIFO 过期等核心规则不在本仓。
- 不做京豆定价、京豆活动规则定义、京豆收支统计看板（属京豆主域其他应用）。
- ERP 实物订单的履约、物流、退款资金等由 ERP/物流/支付平台负责，本仓仅监听其 MQ 驱动兑换单状态。

## 在组织中的位置

- **上游（调用方）**：C 端兑换前端/小程序（经 ExchangeOrderCommandApi 提交/取消兑换、查询）；Shop 端运营后台（ShopExchangeOrderQueryApi / AdminOptApi）。[ExchangeOrderCommandApiImpl.java:39-46]
- **下游（被调方）**：
  - **积分中台京豆 JSF（PointGateway → JingBeanJsfFacade）**：扣减/回滚/查余额京豆 —— **本仓消费京豆的唯一通道**。[PointGatewayImpl.java]
  - 权益族网关：CouponGateway / CouponPackageGateway / JdPassSubmitOrderGateway(ERP 下单) / Vircard/Vsc(卡密) / JdExpress / JdHealth / JdRead / PayCoupon / PlusCooperator。
  - 校验/风控：UserGateway(实名) / PlusGateway(PLUS) / PinGroupCheckGateWay(人群包) / RiskServiceGateway / AreaStockGateway / BlackProvinceGateway。
  - 支付/促销：PayPlatformGateway(支付链接) / MixPayGateway / PromotionGateway(促销 token)。
- **消息上游（MQ 生产方）**：ERP 实物订单系统（取消/完成/退款/POP 出库/自营出库/对账消息）、权益过期消息源。
- **中间件**：JIMDB(库存/限购缓存、分布式锁、兑换单缓存)、Elasticsearch(兑换单查询)、DUCC(动态配置 50+ 开关)、DongSequence(分布式 ID)、DongJob(SyncStockJob 调度)。

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md

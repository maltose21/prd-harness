# jd-sep common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ShopHandlerUtilService.checkBusinessCancelNotRollbackStock`：取消不退库存是业务组能力，漏写会造成库存错回。
- `ExchangeWareHandler.checkSwitchRule`：新老链路分流错误会导致同一需求落错系统。
- `SepShopExchangeServiceImpl.queryErpOrderDetail`：物流信息修改/查询依赖 ERP 订单详情，不能只看商城订单。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次1-jd-sep]

- TRD-2026-H1-1：成本分摊字段只落库不同步缓存，会导致新架构兑换下单读不到分摊信息。
- TRD-2026-H1-1：每日兑换时间段配置同时存在租户和活动维度，PRD需写清开关优先级和默认关闭逻辑。
- TRD-2026-H1-5：sepsoa异步取消任务若不持久化`rollbackType`，重试时可能回到默认作废权益链路。
- TRD-2026-H1-19：前端切量解析不到pin时按不命中处理，若PRD写成随机切流会影响灰度判断。
- TRD-2026-H2-15：刷plusCooperatorSkuType时缓存、ES、DB不同步会造成商品模式判断不一致。
- TRD-2025-Q3-17：ERP库存验资上线要求不降级库存校验，超时策略和灰度观察必须写清（代码已验证AreaValidateServiceImpl）。
- TRD-2025-Q2-21：PLUS大促动态库存任务如果未写执行结果透出和撤销/补偿，运营无法确认库存追加是否成功。

## [TRD-批次5-jd-sep]

- TRD-2026-H2-14指出“查缓存→查DB→插入”的check-then-act不是原子操作，首轮并发会穿透缓存并触发`se_customer`唯一键冲突。
- TRD-2025-Q1-10洗豆异常场景必须区分“积分已扣、京豆未发”“积分未扣、京豆未发”“回滚失败”三类，不可只给统一失败提示。
- TRD-2025-Q1-10挽单验资若绕过余额校验，可能导致用户积分不足仍进入兑换或补偿，带来资损和对账差异。

## [TRD-批次6-jd-sep]

- TRD-2026-H1-13引凤商品禁止兑换同时落在sep-soa/sep-client和fin-point-mall；若只改一个入口，用户可能通过另一入口继续兑换引凤商品(来源:TRD-2026-H1-13-引凤京豆改造)。
- TRD-2026-H1-26积分商城DongBoot升级后兑换与取消兑换接入BizLog；服务描述、幂等参数或同步/异步结果通知不清晰会造成调用方重复兑换、重复取消或误判成功(来源:TRD-2026-H1-26-积分商城DongBoot系分)。
- TRD-2026-H2-6 dongdal一键迁移暴露common.properties位置导致bean未注册、dongdal与druid/vtdriver/mysql-connector版本冲突、依赖文档缺失等问题；商城数据源升级需先完成依赖冲突清单(来源:TRD-2026-H2-6-dongdal一键迁移)。
- TRD-2025-Q4 ATP上线方案涉及sepsoa配置和接入指南；未定位到当前代码锚点，相关需求应按“接入治理风险”处理，不写成已落地业务能力(来源:TRD-2025-Q4-ATP上线方案,业务描述未代码确认)。

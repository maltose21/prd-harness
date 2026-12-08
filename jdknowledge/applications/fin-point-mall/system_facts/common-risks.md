# fin-point-mall common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ExchangeOrderQueryDomainService.checkUserCanCancelMixPay`：混合支付取消条件多，漏掉积分/支付任一状态都会错判。
- `SyncExchangeOrderLimitController.syncOldActivityWare`：老活动商品同步需要区分新旧数据源。
- `CurrentLimitingCheckHandler.doCheck`：兑换链路有限流检查，高峰需求需写降级/提示。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次1-fin-point-mall]

- TRD-2026-H1-1：成本分摊金额与优惠金额不一致会导致提报或结算资损，PRD需写清金额校验口径。
- TRD-2026-H1-1：开启每日兑换时间段后，活动总周期与当天时间段双重校验不一致会造成可兑/不可兑误判。
- TRD-2026-H1-5：`rollbackType`传错会把仅退积分误走作废权益，需写明默认值、白名单和错误返回。
- TRD-2026-H2-7：地址加密治理不允许密文和明文长期并存，历史刷数和比对任务失败会留下高敏字段风险。
- TRD-2026-H2-15：手机号-手机号模式切换前必须让plus下架活动商品，否则存量pin-手机号模式与新模式并发会卡单。
- TRD-2025-Q4-更新库存幂等：库存更新/回滚缺少幂等键会导致重复扣减或重复返还（代码已验证ActivityWareSliceUtil.buildStockSliceIdempotentKey）。
- TRD-2025-Q3-17：ERP库存接口超时或无货拦截不符合预期会直接影响兑换成功率，需监控库存拦截报错（代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal）。

## [TRD-批次6-fin-point-mall]

- TRD-2026-H1-18积分商城Jimdb数据倾斜通过JSF接口注册和DUCC配置`jimDB.max.scan.total.count`控制扫描上限；治理需求需同时写接口注册、扫描阈值和回滚观察，避免一次性大扫描放大倾斜(来源:TRD-2026-H1-18-Jimdb数据倾斜)。
- TRD-2026-H1-18永不过期兑换限制key清除针对“活动已结束但兑换限制key永不过期”场景；清理需求必须限定已结束活动、限制key和可回滚范围，不能全量删除活动限制缓存(来源:TRD-2026-H1-18-永不过期key清除)。
- TRD-2026-H1-26积分商城DongBoot升级故障复盘指向数据库网关故障；中间件升级后的兑换链路需保留数据库网关异常监控和降级方案(来源:TRD-2026-H1-26-dongboot升级故障复盘)。
- TRD-2026-H1-13引凤京豆改造要求fin-point-mall禁止引凤商品兑换；新商城侧若未同步禁止规则，会与sep入口产生兑换口径不一致(来源:TRD-2026-H1-13-引凤京豆改造)。

## [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R039] `TransactionOrderServiceImpl.updateOrderStatus`：订单状态与 Saga 状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeException 触发事务失败，避免调用方把部分更新当成功。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/transaction/service/impl/TransactionOrderServiceImpl.java:83#TransactionOrderServiceImpl.updateOrderStatus,last_verified:2026-12-08)。

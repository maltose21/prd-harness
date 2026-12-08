# point-shop-sep common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ScoreExchangeProviderServiceImpl.exchangeOperateAsync`：异步通兑存在延迟订单，PRD 需写查询与补偿。
- `ScoreOperateRpcServiceImpl.rollBackScore`：回滚方向由 operateType 决定，传错会资损。
- `ExportApiController.queryUserInfoByPhoneNum`：手机号查用户涉及隐私授权和脱敏。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次1-point-shop-sep]

- TRD-2026-H2-3：店铺迁移新架构时，余额查询、扣减和回滚任一能力缺失都会导致兑换链路不可闭环。
- TRD-2026-H2-15：手机号查询或透传涉及隐私授权，不能把手机号明文落在日志或无授权接口中。
- TRD-2025-Q3-7：订单日志查询若只查同步结果，会遗漏`exchangeOperateAsync`异步处理中状态。
- TRD-2025-Q4-积分商城异业迁移：供应商适配缺pointsType/site/tenantId/businessGroup会构造失败并抛业务异常。
- TRD-2025-Q4-兑换虚拟组套：虚拟组套需要上游明确拆分口径，否则通兑侧无法判断子商品积分扣减/回滚明细。
- TRD-2025-Q4-更新库存幂等：积分回滚方向和库存回滚方向容易混写，PRD需分清账户积分回滚与商城库存返还。
- TRD-2026-H1-1：京豆成本和促销成本写XML时，platform/department维度映射错误会影响结算口径。

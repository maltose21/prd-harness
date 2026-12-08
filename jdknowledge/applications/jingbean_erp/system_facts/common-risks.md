# jingbean_erp common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters`：豆池缓存扣减参数不完整会失败，预算链路要保证金额、业务、类型齐全。
- `JingbeanServiceImpl.createCallerBusiness`：只建调用方不建业务关系会导致授权不可用。
- `JingbeanServiceImpl.sendPoolCompareMessage`：比对消息异步，PRD 不能承诺即时对齐。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次4-jingbean_erp]

- TRD-2025-Q4风险：ERP订单迁移实际实现仓待复核，若直接写成jingbean_erp实现会污染P域事实。
- TRD-2025-Q4风险：新老服务并行消费同一兑换单同类消息时，缺少分布式锁会造成重复状态推进或重复回滚。
- TRD-2025-Q4风险：订单取消/退款若绕过SAGA取消链路，会让积分回滚与兑换单状态不一致。
- TRD-2026-H1-28风险：库存清单合并资料内容不足，若从标题补造接口/字段会产生无来源事实。
- TRD-批次4风险：P域预算预警和订单MQ迁移属于相邻能力，PRD需先确认当前责任系统再写实施方案。

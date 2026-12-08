# newsoa.jpos common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `JpeasTaskServiceBaseService.ruleFilter`：任务过滤规则会导致部分任务不执行，PRD 要说明过滤原因展示。
- `JingBeanExpireQueryRpcServiceImpl.covertPointsExpireQueryRequestDTO`：请求转换字段缺失会影响过期查询结果。
- `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚幂等依赖原交易，不能仅凭用户和金额回滚。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-03风险：旧类目接口下线若只改页面不改后端订阅/缓存，会导致运营后台类目展示与实际可选类目不一致。
- TRD-2025-Q1-06风险：四级成本字段上线后，数仓调度未同步会让运营后台已填字段在报表侧丢失。
- TRD-2025-Q2-27风险：重复pin聚合逻辑若与worker逐条发扣豆逻辑不一致，会导致活动规则展示金额与实际发放金额不一致。
- TRD-2026-H1-17风险：科技主体配置化后，DUCC值缺失或格式错会直接影响收款主体判断，需保留默认值和告警。
- TRD-2026-H1-15风险：活动创建同步刷新库存缓存失败时必须告警，否则配置简化后人工初始化入口减少会放大库存不可用风险。

# jpos-board common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ActivityIncomeExpendStatController.query7Days`：近 7 天趋势和分页明细口径不同，PRD 图表要分开描述。
- `RealTimeDataController.queryRealTime`：看板存在数据权限类型，新增指标需校验可见范围。
- `RealTimeDataController.queryRealTime`：实时指标依赖实时数据源，不能承诺与离线报表完全一致。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次5-jpos-board]

- TRD-2026-H1-11缺少`stat_activity_detail_d`复合索引会导致看板统计查询全表扫描，直接引发慢SQL或查询失败。
- TRD-2025-Q2-13没有domain维度会让“谁花了钱、用于什么”无法复盘，PRD需把费用归因作为验收口径。
- TRD-2025-Q3-19大数据升级只改执行引擎不改看板口径，否则历史趋势会出现不可解释断点。

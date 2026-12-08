# jingbean-data-work common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `IncomeExpendMqListener.checkFilterIncomeExpendMq`：过滤规则错误会导致统计漏数。
- `ReRunIncomeExpendMonthServiceImpl.handle`：回跑需要限定月份和范围，避免覆盖正常统计。
- `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`：保存/更新幂等不清会导致统计重复。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13调用方未传系统标识会导致domain为空，后续费用效率分析只能看到总量不能归因。
- TRD-2025-Q3-19 Spark升级若只看任务成功不核对字段口径，可能把历史统计口径漂移带入看板。
- TRD-其他-KSA跨境流水如果未保留tenantId/site，沙特数据会污染国内站点统计。

# jingbean.dataBack.worker common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `TaskBaseService.updateFailedTask`：解锁范围过大可能导致并发重复处理。
- `DetailService.resetSyncFailureTask`：重置失败任务若不保留原因会影响追溯。
- `DetailService.updateSyncSucc`：成功状态更新失败会导致重复回刷。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

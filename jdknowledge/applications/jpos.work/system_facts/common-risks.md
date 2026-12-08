# jpos.work common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `BusinessTaskService.updateBusinessTaskLock`：任务锁未释放会阻塞后续执行。
- `ActivityExpiredService.doActivityExpiredErpService`：提醒筛选进行中活动，已结束/未开始活动不会按同口径提醒。
- `WarningActivityService.doWarningActivityBalanceService`：豆池余额预警有开关痕迹，配置关闭会导致不提醒。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

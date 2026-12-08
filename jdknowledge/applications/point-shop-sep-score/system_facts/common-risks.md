# point-shop-sep-score common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat`：幂等校验漏掉会重复回滚积分。
- `ScoreRollBackConsumeOperateHandler.checkScoreRule`：风控规则不通过不能继续回滚。
- `IncomeIdempotCheckServiceImpl.check`：收入发放缺幂等键会重复发积分。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

# jbeanAccount common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ValidRule24Action.saveExpireUser`：库表索引配置错误会漏扣或重复扣。
- `ExpireJpeasAction.rollbackeDeductExpireJpeas`：回滚必须按原批次，不能按用户余额反推。
- `ExpireJpeasStep1Action.saveUserLastYearBalance`：历史余额快照缺失会导致过期计算不可追溯。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次5-jbeanAccount]

- TRD-2025-Q1-02过期扣减若未保存年度/月度快照，补算时会把当前余额误当历史余额，导致过期金额偏差。
- TRD-2025-Q2-13调用方不传系统标识或domain时，营销费用无法按投放点位/触点归因。
- TRD-其他-KSA跨境站点字段若遗漏site或tenantId，会把沙特业务流水混入默认站点统计。

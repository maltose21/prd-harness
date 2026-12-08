# points-expire common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler`：批量扣减失败必须进入重试，不可静默跳过。
- `UserBalanceContrastTaskServiceImpl.contrastHandler`：账本与年度表差异需对账，否则影响过期准确性。
- `UserExpireBeansDeductHandler.buildConsumeRequest`：过期扣减是消费动作，需具备幂等/流水号。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次5-points-expire]

- TRD-2025-Q1-02演练日志明确有“not real deduct”模式，验收时必须确认真实扣减开关状态，避免误以为已完成资损扣减。
- TRD-2025-Q2-7用户登录即查过期会产生大量无效查询，PLUS提醒应避免将3000w用户流量压到实时链路。
- TRD-2026-H1-16推送失败表需要单独复核失败原因，策略命中失败不能回退成无差别老推送。

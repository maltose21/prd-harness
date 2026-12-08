# jingbean-binlake common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `AbstractBeanBalanceMessageListener.onMessage`：吞掉异常会导致 MQ 不重试，引发缓存不一致。
- `JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat`：重复回滚消息必须识别，否则会放大资损。
- `JingbeanTradeRollbackMqMessageListener.buildCustomerTransactionRequestDto`：交易请求转换字段缺失会影响用户可见流水。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次5-jingbean-binlake]

- TRD-2025-Q3-21如果过期任务插入不做幂等，pin+years唯一键冲突会反复报错并影响binlake消费稳定性。
- TRD-2025-Q2-7 binlake消息同时有delete和insert，消费者若只处理insert会造成PLUS过期提醒人群不一致。
- TRD-其他-010日志留痕若把查询类成功日志全量输出，可能造成日志噪声；文档要求查询失败才打、写类全打。

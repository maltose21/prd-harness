# jingbean-binlake business-rules

> 每条规则锚点均来自 `~/jd-repos/jingbean-binlake` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jingbean-binlake-R001] `AbstractBeanBalanceMessageListener.onMessage`：MQ 消费失败要抛异常触发重试，消息处理不能吞异常(last_verified:2026-11-02)。
- [jingbean-binlake-R002] `AbstractBeanBalanceMessageListener.updateJingbeanCache`：普通京豆余额变更后更新缓存，余额展示依赖缓存一致性(last_verified:2026-11-02)。
- [jingbean-binlake-R003] `AbstractBeanBalanceMessageListener.updateMarketingbeanCache`：营销豆余额也有独立缓存更新，不能混用普通豆缓存(last_verified:2026-11-02)。
- [jingbean-binlake-R004] `JingbeanExpireBinlakeMqMessageListener.dealColumnData`：过期变更由专门监听处理，过期类需求需关注异步同步延迟(last_verified:2026-11-02)。
- [jingbean-binlake-R005] `JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat`：交易回滚有重复判断，逆向消息需要幂等(last_verified:2026-11-02)。
- [jingbean-binlake-R006] `JingbeanTradeRollbackMqMessageListener.rollbackNotSuccess`：回滚结果要识别失败状态，失败消息不能当成功落展示(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次5-jingbean-binlake]

- [jingbean-binlake-R007] `ExpiredTaskServiceImpl.insert`:用户营销豆过期任务表按pin+years唯一索引去重，重复插入应记录并跳过，不能持续抛错阻断订阅消费(来源:TRD-2025-Q3-21-binlake唯一键冲突,代码已验证ExpiredTaskServiceImpl.insert,last_verified:2026-09-06)。
- [jingbean-binlake-R008] `MarketingbeanBalanceBinlakeMqMessageListener.handleMessage`:营销豆余额binlake消息按pin、id、end_time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口(来源:TRD-2025-Q2-7-plus过期通知,代码已验证MarketingbeanBalanceBinlakeMqMessageListener.handleMessage,last_verified:2026-09-06)。
- [jingbean-binlake-R009] `BinLakeMqListener.onMessage`:binlake消费基类负责批量反序列化并分发insert/update/delete，新增日志留痕或订阅要保留异常抛出语义(来源:TRD-其他-010-日志留痕,代码已验证BinLakeMqListener.onMessage,last_verified:2026-09-06)。
- [jingbean-binlake-R010] `ExpiredTaskServiceImpl.queryExpiredTask`:写过期任务前需先按pin/year查询已存在记录，避免`expired_task_0710`唯一键冲突反复触发(来源:TRD-2025-Q3-21-binlake唯一键冲突,代码已验证ExpiredTaskServiceImpl.queryExpiredTask,last_verified:2026-09-06)。
- [jingbean-binlake-R011] `MarketingbeanBalanceBinlakeMqMessageListener.updateLimit`:营销豆余额binlake更新事件会刷新用户上限缓存，过期通知依赖该缓存与任务表一致(来源:TRD-2025-Q2-7-plus过期通知,代码已验证MarketingbeanBalanceBinlakeMqMessageListener.updateLimit,last_verified:2026-09-06)。

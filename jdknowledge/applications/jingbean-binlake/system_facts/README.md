# jingbean-binlake system_facts

> P2 已从 `~/jd-repos/jingbean-binlake` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/jingbean-binlake`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次5-jingbean-binlake]

- TRD-批次5覆盖binlake过期任务唯一键冲突、过期通知binlake订阅和账务日志留痕，来源为C/S域。
- TRD-2025-Q3-21已验证`ExpiredTaskServiceImpl.insert`当前可捕获DuplicateKeyException，解决`expired_task_0710` pin+years重复插入。
- TRD-2025-Q2-7 PLUS过期通知要求大数据出数后通过binlake订阅发MQ，binlake是过期提醒链路的异步桥。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jingbean-binlake-R001] | MQ 消费失败要抛异常触发重试，消息处理不能吞异常 | business-rules.md#业务规则要点 | AbstractBeanBalanceMessageListener.onMessage | 2026-11-02 |
| [jingbean-binlake-R002] | 普通京豆余额变更后更新缓存，余额展示依赖缓存一致性 | business-rules.md#业务规则要点 | AbstractBeanBalanceMessageListener.updateJingbeanCache | 2026-11-02 |
| [jingbean-binlake-R003] | 营销豆余额也有独立缓存更新，不能混用普通豆缓存 | business-rules.md#业务规则要点 | AbstractBeanBalanceMessageListener.updateMarketingbeanCache | 2026-11-02 |
| [jingbean-binlake-R004] | 过期变更由专门监听处理，过期类需求需关注异步同步延迟 | business-rules.md#业务规则要点 | JingbeanExpireBinlakeMqMessageListener.dealColumnData | 2026-11-02 |
| [jingbean-binlake-R005] | 交易回滚有重复判断，逆向消息需要幂等 | business-rules.md#业务规则要点 | JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat | 2026-11-02 |
| [jingbean-binlake-R006] | 回滚结果要识别失败状态，失败消息不能当成功落展示 | business-rules.md#业务规则要点 | JingbeanTradeRollbackMqMessageListener.rollbackNotSuccess | 2026-11-02 |
| [jingbean-binlake-R007] | 用户营销豆过期任务表按pin+years唯一索引去重，重复插入应记录并跳过，不能持续抛错阻断订阅消费 | business-rules.md#TRD-批次5-jingbean-binlake | ExpiredTaskServiceImpl.insert | 2026-09-06 |
| [jingbean-binlake-R008] | 营销豆余额binlake消息按pin、id、end_time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口 | business-rules.md#TRD-批次5-jingbean-binlake | MarketingbeanBalanceBinlakeMqMessageListener.handleMessage | 2026-09-06 |
| [jingbean-binlake-R009] | binlake消费基类负责批量反序列化并分发insert/update/delete，新增日志留痕或订阅要保留异常抛出语义 | business-rules.md#TRD-批次5-jingbean-binlake | BinLakeMqListener.onMessage | 2026-09-06 |
| [jingbean-binlake-R010] | 写过期任务前需先按pin/year查询已存在记录，避免expired_task_0710唯一键冲突反复触发 | business-rules.md#TRD-批次5-jingbean-binlake | ExpiredTaskServiceImpl.queryExpiredTask | 2026-09-06 |
| [jingbean-binlake-R011] | 营销豆余额binlake更新事件会刷新用户上限缓存，过期通知依赖该缓存与任务表一致 | business-rules.md#TRD-批次5-jingbean-binlake | MarketingbeanBalanceBinlakeMqMessageListener.updateLimit | 2026-09-06 |
| [E001] | CacheEnum缓存类型 | data-model.md#状态枚举 | CacheEnum | 2026-11-02 |
| [E002] | RedisType缓存类型 | data-model.md#状态枚举 | RedisType | 2026-11-02 |
| [E003] | MarketingStateEnum营销豆状态 | data-model.md#状态枚举 | MarketingStateEnum | 2026-11-02 |
| [E004] | RefundUmp退款回滚监控类型 | data-model.md#状态枚举 | RefundUmp | 2026-11-02 |

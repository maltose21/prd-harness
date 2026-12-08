# jingbean-binlake data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- TransactionDetail：交易流水。
- DbRule/DbExpireRule：数据同步规则。
- PinCardDictEntity：用户维度字典。

## 状态/枚举

- [E001]CacheEnum/[E002]RedisType：缓存类型 (last_verified:2026-11-02)。
- [E003]MarketingStateEnum：营销豆状态 (last_verified:2026-11-02)。
- [E004]RefundUmp：退款回滚监控类型 (last_verified:2026-11-02)。

## [TRD-批次5-jingbean-binlake]

- TRD-2025-Q3-21`expired_task_0710`包含id、pin、years、create_date等字段，唯一索引为`uniq_pin_years(pin,years)`。
- TRD-2025-Q2-7过期通知binlake消息来自近30天过期营销豆新数据表，消息中可能包含insert和delete变更。
- TRD-其他-010日志留痕要求日志字段至少能区分接口名、入参、返回码、异常和调用耗时，便于后续分割解析。

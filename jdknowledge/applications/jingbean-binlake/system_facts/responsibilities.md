# jingbean-binlake responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/jingbean-binlake`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 消费 Binlake/JMQ 数据变更，更新用户京豆与营销豆余额缓存。
- 处理京豆交易回滚消息，构造用户可见信息和交易请求。
- 监听过期、余额和流水类变更，用于数据同步和缓存一致性。

## 不做什么

- 不承接前台业务请求。
- 不定义京豆发放/扣减规则。
- 不替代核心账本，只做同步、缓存和消息补偿。

## 职责边界判断

- 若需求需要“京豆 Binlake 变更消费与缓存/回滚同步”，优先纳入 `jingbean-binlake` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `jingbean-binlake`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## [TRD-批次5-jingbean-binlake]

- TRD-2025-Q3-21 jingbean-binlake负责把台账变更转换为过期任务或缓存更新，遇到重复键应在本层幂等吸收。
- TRD-2025-Q2-7 jingbean-binlake在PLUS过期通知链路中负责连接离线计算结果和业务触达MQ。
- TRD-其他-010日志留痕中jingbean-binlake负责保留消息消费异常和处理结果，方便发扣豆失败追踪。

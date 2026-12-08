# jingbean-data-work responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/jingbean-data-work`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 消费京豆系统消息，统计用户收支、月度统计和用户维度汇总。
- 提供用户统计 RPC 保存/更新能力和回跑处理。
- 按消息类型过滤、构造统计实体并写入统计数据。

## 不做什么

- 不负责京豆真实余额扣减。
- 不负责活动配置。
- 不直接面向 C 端页面。

## 职责边界判断

- 若需求需要“京豆收支统计与用户月统计消费”，优先纳入 `jingbean-data-work` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `jingbean-data-work`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13 jingbean-data-work负责把发/扣接口调用方传入的系统标识转成可分析的domain口径。
- TRD-2025-Q3-19 jingbean-data-work负责Spark任务升级、回归校验和升级问题排查，不改变业务归因口径。
- TRD-其他-KSA jingbean-data-work负责保留跨境交易流水字段并向下游统计/看板提供一致数据。

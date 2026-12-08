# newsoa.jpos responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/newsoa.jpos`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 提供老 SOA 侧京豆发放、扣除、强制消费、回滚和过期查询服务。
- 包含 JPOS job 任务基类、MQ 任务查询和活动规则服务。
- 向外暴露 RPC 服务，兼容老业务调用。

## 不做什么

- 不负责新 DDD 积分商城兑换订单。
- 不负责运营后台页面。
- 不直接沉淀新域知识正文，只作为老 SOA 代码事实。

## 职责边界判断

- 若需求需要“JPOS SOA 发扣退与过期查询任务”，优先纳入 `newsoa.jpos` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `newsoa.jpos`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-06职责：newsoa承接activity_cost_belong成本归属模型，保障四级成本字段进入后端规则与数仓链路。
- TRD-2025-Q2-27职责：newsoa承接activity_rules_items规则明细持久化，保证重复pin聚合后仍能被worker逐条处理。
- TRD-2025-Q4职责：类目缓存同步需求在O域登记，PRD需显式标注运营后台与缓存任务执行方的职责边界。
- TRD-2026-H1-15职责：活动配置简化中，soa承担兑换转发、兑换次数限制查询、库存前置判断和取消兑换库存回滚判断。
- TRD-2026-H1-17职责：newsoa承担科技收款主体配置读取与生效，不承担项目管控MKT子任务页面展示。

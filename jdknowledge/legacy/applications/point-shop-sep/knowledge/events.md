# point-shop-sep 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/23-point_shop_sep.md §6/§7 + 源码 grep 核实（jmq/MessageProducer/MessageListener）。

## 无 MQ 事件

**本仓不使用 MQ。** 全量源码核实（grep jmq/MessageProducer/MessageListener/JmqListener 于 `*/src/main`）无任何 MQ 生产者/消费者/监听器。所有跨系统交互均为**同步 JSF + HTTP**：

- 通兑、京豆增减查回滚、冻结查询、登录态校验、风控校验 → 全部同步 JSF（见 api.md 跨系统接口表）。
- 兑鸥对外通兑 → 同步 HTTP（export-web）转调 JSF。

## 异步处理 ≠ MQ：延迟单定时任务

本仓唯一的"异步"语义是**疑似风险单的延迟到账**，由**定时任务**实现，非 MQ：

- 疑似风险单（风控=SUSPECTED）保存时设 `delayOrderDate = 创建时间 + 1天`。[ScoreExchangeManagerImpl.java:297-300；BR-PSS-08]
- 定时任务按 businessType 捞取到期延迟单，重走通兑主流程补兑。[ScoreExchangeServiceImpl.java:180-196]
- 任务调度经 sep-internal-api TaskDispatcherProviderService（JSF），非消息队列。[soa/jsf-consumer.xml:16-18]

## 监控埋点（非事件，附记）

- 每次京豆调用按 `key` + `key_tenantId` 双埋点（全局维度 + 租户维度 UMP 监控）。调用点示例：京豆增（incomeBeans）的全局 `JBEAN_INCOME_BEANS` 与租户 `getTenantUmpKey(...)` 双 registerInfo。[PointsScoreSupplier.java:297-298（埋点调用点）；getTenantUmpKey 拼 key_tenantId 见 :759-762]

# jd-sep events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- Exchange/Cancel 相关 handler 接收 API 调用。

## 发送/后续触发

- 取消/提交链路会调用库存、积分、优惠券、物流等下游；具体外部消息需按业务线复核。
## [TRD-批次1-jd-sep]

- TRD-2026-H1-5：取消兑换采用任务异步执行方式，`rollbackType`通过taskData在任务链路中传递。
- TRD-2026-H1-19：前端切量接口运行时从DUCC读取页面比例、pin白名单和降级开关。
- TRD-2026-H1-23：自动下架上线要求sepsoa配置关键词告警“自动下架”并按单机、5%、20%、50%、100%灰度。
- TRD-2026-H2-15：`WareTableSyncCacheHandler`监听MySQL binlog后发送MQ消费处理活动商品缓存同步。
- TRD-2025-Q3-17：ERP库存验资依赖`AreaStockStateExport` JSF consumer，超时时间300ms、retries=0（代码已验证spring-config-jsf-consumer.xml）。
- TRD-2025-Q2-21：PLUS大促活动商品动态定时新增库存属于任务/配置触发，不应承诺同步立即生效。

## [TRD-批次5-jd-sep]

- TRD-2026-H2-14用户行为MQ入口会写`se_customer`，重复投递时需要与SOA/API入口共用幂等语义。
- TRD-2025-Q1-10洗豆应急要求按pin查询失败兑换清单，后续人工处置事件必须携带原业务流水号。
- TRD-2025-Q1-10洗豆回滚事件需拆分积分回滚和京豆回滚两类结果，便于对账、补偿和人工复查。

## [代码同步2026-12-08-jd-sep]

- [jd-sep-R041] `ActivityWareEsSyncHandler.onMessage`：活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ActivityWareEsSyncHandler.java:48#ActivityWareEsSyncHandler.onMessage；jd-sep:jd-sep-es/src/main/java/com/jd/sep/es/service/impl/ActivityWareEsServiceImpl.java:396#ActivityWareEsServiceImpl.saveOrUpdate,last_verified:2026-12-08)。

# fin-point-mall events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- TransactionOrderServiceImpl/CancelExchangeOrderCheckHandler 等订单检查处理器承接订单事件。

## 发送/后续触发

- 取消链路调用积分、支付、库存等外部能力；活动同步写新域数据。
## [TRD-批次1-fin-point-mall]

- TRD-2026-H1-5：取消兑换失败重试次数大于等于1次触发UMP报警，监控取消兑换JSF调用量、成功率和耗时。
- TRD-2026-H1-23：自动下架联动中本仓关注提单JSF监控和错误日志关键词“自动下架商品异常”。
- TRD-2026-H2-15：`WareTableSyncCacheHandler`通过MySQL binlog触发MQ消费，同步`se_ware_custom`相关缓存和ES。
- TRD-2026-H2-7：地址加密历史刷数通过后门接口分页触发，配套明密文比对任务输出异常数据。
- TRD-2026-H2-3：汪贝/古井贡酒迁移依赖老积分商城MQ初始化店铺类目缓存后再走新架构兑换。
- TRD-2025-Q4-更新库存幂等：库存更新幂等修复要求库存变更/回滚事件能按幂等键识别重复请求（代码已验证StockSliceRepositoryImpl）。

## [TRD-批次6-fin-point-mall]

- TRD-2026-H1-18 Jimdb数据倾斜治理事件包括JSF接口注册检查、DUCC扫描阈值配置和上线后扫描观察；这些是缓存治理事件，不是兑换状态事件(来源:TRD-2026-H1-18-Jimdb数据倾斜)。
- TRD-2026-H1-26积分商城DongBoot升级要求兑换和取消兑换接入BizLog；BizLog应作为灰度观察事件，覆盖新老商城转发链路(来源:TRD-2026-H1-26-积分商城DongBoot系分)。

## [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R035] `ExceptionExchangeOrderSagaAutoRecoveryJob.execute`：异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL_EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:33#ExceptionExchangeOrderSagaAutoRecoveryJob.execute；fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:193#ExchangeOrderRecoveryDomainService.handleDbGroups；fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694#DuccGatewayImpl.isRetryCountOver/getStuckDuration,last_verified:2026-12-08)。
- [fin-point-mall-R040] `TransactionRepositoryImpl.findRetryNodeByTxId`：恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga_execute_plan 当前索引关联 saga_action_record 获取 actionName；终态或缺记录时返回空并跳过恢复。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/transaction/repository/impl/TransactionRepositoryImpl.java:109#TransactionRepositoryImpl.findRetryNodeByTxId,last_verified:2026-12-08)。

# fin-point-mall system_facts

> P2 已从 `~/jd-repos/fin-point-mall` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `mall`
- source_path: `~/jd-repos/fin-point-mall`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`
## [TRD-批次1-fin-point-mall]

- TRD批次1覆盖K商城兑换与L PLUS权益中归属新积分商城消费侧的取消兑换、兑换提单、风控、地址/手机号隐私、plus异业权益和成本分摊事实（来源:TRD-批次1-KL-54篇）。
- 2026年TRD按当前架构直接吸收，2025及以前仅写入已定位源码锚点或明确标注业务描述未代码确认的事实（来源:TRD-批次1-分层策略）。
- 本批次新增事实优先落在 `business-rules`、`capabilities`、`responsibilities`、`data-model`、`common-risks`、`events` 六类文件，供PM写需求时检索（来源:TRD-批次1-写入约定）。
- 与老积分商城/sepsoa联动的事实只描述fin-point-mall需要承接的兑换、取消、透传、监控和缓存边界，不把sepsoa职责写成本仓主责（来源:TRD-2026-H1-5-取消兑换回滚标识;TRD-2026-H2-15-异业手机号模式）。
- 历史TRD中未找到当前源码锚点的类名不进入正文，已在 `/tmp/trd-extraction-kl-report.md` 过期未写入清单列出（来源:TRD-批次1-验收报告）。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [fin-point-mall-R001] | 用户端取消前会校验是否可取消 | business-rules.md#业务规则要点 | ExchangeOrderQueryDomainService.checkUserCanCancel | 2026-11-02 |
| [fin-point-mall-R002] | 取消还要校验用户授权 | business-rules.md#业务规则要点 | ExchangeOrderQueryDomainService.checkUserCanCancelAuth | 2026-11-02 |
| [fin-point-mall-R003] | 混合支付取消需同时看商品类型、积分操作状态等条件 | business-rules.md#业务规则要点 | ExchangeOrderQueryDomainService.checkUserCanCancelMixPay | 2026-11-02 |
| [fin-point-mall-R004] | 支持同步旧活动到新订单限制域 | business-rules.md#业务规则要点 | SyncExchangeOrderLimitController.syncActivity | 2026-11-02 |
| [fin-point-mall-R005] | 可按活动商品 ID 同步限制数据 | business-rules.md#业务规则要点 | SyncExchangeOrderLimitController.syncActivityWare | 2026-11-02 |
| [fin-point-mall-R006] | 订单日志分页结果有统一构造，审计需求应走日志查询 | business-rules.md#业务规则要点 | QueryExchangeOrderLogListApiResult.of | 2026-11-02 |
| [fin-point-mall-R007] | 活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026） | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApiImpl.submitExchange | 2026-11-02 |
| [fin-point-mall-R008] | 开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段 | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApiImpl.submitExchange | 2026-09-06 |
| [fin-point-mall-R009] | 取消兑换新增rollbackType，DEFAULT回收权益且退积分，ONLY_POINT仅退积分且不作废权益 | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApiImpl.cancelExchange | 2026-09-06 |
| [fin-point-mall-R010] | 仅退积分能力受only.support.rollback.points.shop.product.map店铺+商品类型白名单控制，传错权益类型需抛错返回 | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApiImpl.cancelExchange | 2026-09-06 |
| [fin-point-mall-R011] | 手机号-手机号模式下必须校验ExchangeApiParam.userPhone，订单完成后把手机号写入物流表并传给plus异业发放接口 | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApiImpl.submitExchange | 2026-09-06 |
| [fin-point-mall-R012] | 京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；范围已扩展至五类权益（见R019） | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApiImpl.submitExchange | 2026-11-02 |
| [fin-point-mall-R013] | ERP订单兑换校验库存状态时调用AreaStockStateExport查询区域库存，无货应在兑换校验/兑换接口拦截 | business-rules.md#TRD-批次1-fin-point-mall | AreaStockGatewayImpl.queryAreaStockStateGlobal | 2026-09-06 |
| [fin-point-mall-R014] | 老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略 | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApi.submitExchange | 2026-09-06 |
| [fin-point-mall-R015] | 库存分片幂等键按店铺、批次UUID和用户维度构造，回滚UUID需走同一幂等键模型防重复更新 | business-rules.md#TRD-批次1-fin-point-mall | ActivityWareSliceUtil.buildStockSliceIdempotentKey | 2026-09-06 |
| [fin-point-mall-R016] | 库存缓存、已兑数量缓存和有货缓存使用ActivityWareSliceUtil统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径 | business-rules.md#TRD-批次1-fin-point-mall | StockSliceRepositoryImpl | 2026-09-06 |
| [fin-point-mall-R017] | 保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE_ID+exchangeOrderId+"_BACK"。 | business-rules.md#TRD-批次1-fin-point-mall | PointGatewayImpl.rollBackScore | 2026-12-08 |
| [fin-point-mall-R018] | 1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐 | business-rules.md#TRD-批次1-fin-point-mall | ExchangeOrderCommandApi.cancelExchange | 2026-09-06 |
| [fin-point-mall-R019] | 补充设备缺失新口径：deviceInfoDTO 为 null 时营销风控与 RCS 均不发起请求、直接放行并打 WARN；对象存在但 eid 为空仍请求风控；多 IP 仍取第一个。 | business-rules.md#代码同步2026-11-fin-point-mall | RiskControlService.checkRiskForSubmitExchange | 2026-12-08 |
| [fin-point-mall-R020] | 兑换商品类型映射风控营销资源类型，未映射类型跳过风控放行 | business-rules.md#代码同步2026-11-fin-point-mall | RiskServiceGatewayImpl.findRsTypeByExchangeWareType | 2026-11-02 |
| [fin-point-mall-R021] | 生活服务包非优惠券走风控专用通道plusPointTransaction | business-rules.md#代码同步2026-11-fin-point-mall | RiskServiceGatewayImpl.queryStrategy | 2026-11-02 |
| [fin-point-mall-R022] | 每人每月/每年限购+可配置重置周期，缓存key按下单时间算周期 | business-rules.md#代码同步2026-11-fin-point-mall | ActivityWareServiceImpl.buildExchangeLimitWareCacheKey | 2026-11-02 |
| [fin-point-mall-R023] | 绑定主活动限购的限购次数和重置周期按主活动配置计算 | business-rules.md#代码同步2026-11-fin-point-mall | ActivityServiceImpl.buildActivityLimitCacheKey | 2026-11-02 |
| [fin-point-mall-R024] | BPinPlus业务组兑换需PLUS会员+Bpin企业购双资格，sendPay打标 | business-rules.md#代码同步2026-11-fin-point-mall | UserCheckHandler.doCheck | 2026-11-02 |
| [fin-point-mall-R025] | 无需积分回退业务组效期中断不退积分 | business-rules.md#代码同步2026-11-fin-point-mall | PointServiceImpl.rollbackDeductPointFromCancel | 2026-11-02 |
| [fin-point-mall-R026] | 成本分摊仅京豆通业务组写入通下商品XML | business-rules.md#代码同步2026-11-fin-point-mall | JdPassSubmitOrderGatewayImpl.writeCostInProductXML | 2026-11-02 |
| [fin-point-mall-R027] | 白条券取消前验资，降级或参数缺失默认允许取消 | business-rules.md#代码同步2026-11-fin-point-mall | PayCouponHandlerImpl.checkCanCancelRights | 2026-11-02 |
| [fin-point-mall-R028] | 读书资格sku清单内商品兑换前校验PLUS读书资格 | business-rules.md#代码同步2026-11-fin-point-mall | JdReadRightsHandlerImpl.checkReadingQualification | 2026-11-02 |
| [fin-point-mall-R029] | PLUS异业商品8种账号模式，左提单右履约 | business-rules.md#代码同步2026-11-fin-point-mall | WareBusinessService.checkWareCustomProductModel | 2026-11-02 |
| [fin-point-mall-R030] | 物流地址敏感字段加密存储+存量明文二阶段回填 | business-rules.md#代码同步2026-11-fin-point-mall | CompareAddressEncryptJob.execute | 2026-11-02 |
| [fin-point-mall-R031] | 加密验签用户PIN白名单跳过验签 | business-rules.md#代码同步2026-11-fin-point-mall | EncryptedDataValidator.validate | 2026-11-02 |
| [fin-point-mall-R032] | 区域限购特殊sku返回专用文案P-8025 | business-rules.md#代码同步2026-11-fin-point-mall | AreaCheckHandler.doCheck | 2026-11-02 |
| [fin-point-mall-R033] | 新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。 | capabilities.md#代码同步2026-12-08-fin-point-mall | ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions | 2026-12-08 |
| [fin-point-mall-R034] | 当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD_PAY_COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。 | business-rules.md#代码同步2026-12-08-fin-point-mall | JdPayCouponWareTypeRecoveryStrategy.supports | 2026-12-08 |
| [fin-point-mall-R035] | 异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL_EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。 | events.md#代码同步2026-12-08-fin-point-mall | ExceptionExchangeOrderSagaAutoRecoveryJob.execute | 2026-12-08 |
| [fin-point-mall-R036] | 订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。 | business-rules.md#代码同步2026-12-08-fin-point-mall | QueryBuilderConverter 时间窗口补齐 | 2026-12-08 |
| [fin-point-mall-R037] | 通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。 | business-rules.md#代码同步2026-12-08-fin-point-mall | JdPassSubmitOrderGatewayImpl.addStockParam | 2026-12-08 |
| [fin-point-mall-R038] | 权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。 | business-rules.md#代码同步2026-12-08-fin-point-mall | OrderRightExpireGatewayImpl 权益过期终态校验 | 2026-12-08 |
| [fin-point-mall-R039] | 订单状态与 Saga 状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeException 触发事务失败，避免调用方把部分更新当成功。 | common-risks.md#代码同步2026-12-08-fin-point-mall | TransactionOrderServiceImpl.updateOrderStatus | 2026-12-08 |
| [fin-point-mall-R040] | 恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga_execute_plan 当前索引关联 saga_action_record 获取 actionName；终态或缺记录时返回空并跳过恢复。 | events.md#代码同步2026-12-08-fin-point-mall | TransactionRepositoryImpl.findRetryNodeByTxId | 2026-12-08 |
| [E001] | CancelStepType取消步骤和事务步骤 | data-model.md#状态枚举 | CancelStepType | 2026-11-02 |
| [E002] | StepType取消步骤和事务步骤 | data-model.md#状态枚举 | StepType | 2026-11-02 |
| [E003] | SagaTxEnum取消步骤和事务步骤 | data-model.md#状态枚举 | SagaTxEnum | 2026-11-02 |
| [E004] | JdPayTradeStatus京东支付交易状态 | data-model.md#状态枚举 | JdPayTradeStatus | 2026-11-02 |
| [E005] | StockLimitTypeEnum库存限制类型 | data-model.md#状态枚举 | StockLimitTypeEnum | 2026-11-02 |

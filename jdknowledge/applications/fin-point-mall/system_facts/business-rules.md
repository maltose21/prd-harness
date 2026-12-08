# fin-point-mall business-rules

> 每条规则锚点均来自 `~/jd-repos/fin-point-mall` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [fin-point-mall-R001] `ExchangeOrderQueryDomainService.checkUserCanCancel`：用户端取消前会校验是否可取消(last_verified:2026-11-02)。
- [fin-point-mall-R002] `ExchangeOrderQueryDomainService.checkUserCanCancelAuth`：取消还要校验用户授权(last_verified:2026-11-02)。
- [fin-point-mall-R003] `ExchangeOrderQueryDomainService.checkUserCanCancelMixPay`：混合支付取消需同时看商品类型、积分操作状态等条件(last_verified:2026-11-02)。
- [fin-point-mall-R004] `SyncExchangeOrderLimitController.syncActivity`：支持同步旧活动到新订单限制域(last_verified:2026-11-02)。
- [fin-point-mall-R005] `SyncExchangeOrderLimitController.syncActivityWare`：可按活动商品 ID 同步限制数据(last_verified:2026-11-02)。
- [fin-point-mall-R006] `QueryExchangeOrderLogListApiResult.of`：订单日志分页结果有统一构造，审计需求应走日志查询(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
## [TRD-批次1-fin-point-mall]

- [fin-point-mall-R007] `ExchangeOrderCommandApiImpl.submitExchange`:活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）(来源:TRD-2026-H1-1-京豆商城设计+代码同步2026-11,last_verified:2026-11-02)。
- [fin-point-mall-R008] `ExchangeOrderCommandApiImpl.submitExchange`:开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段(来源:TRD-2026-H1-1-京豆商城设计,last_verified:2026-09-06)。
- [fin-point-mall-R009] `ExchangeOrderCommandApiImpl.cancelExchange`:取消兑换新增`rollbackType`，`DEFAULT`回收权益且退积分，`ONLY_POINT`仅退积分且不作废权益(来源:TRD-2026-H1-5-取消兑换回滚标识,last_verified:2026-09-06)。
- [fin-point-mall-R010] `ExchangeOrderCommandApiImpl.cancelExchange`:仅退积分能力受`only.support.rollback.points.shop.product.map`店铺+商品类型白名单控制，传错权益类型需抛错返回(来源:TRD-2026-H1-5-积分商城仅退积分,last_verified:2026-09-06)。
- [fin-point-mall-R011] `ExchangeOrderCommandApiImpl.submitExchange`:手机号-手机号模式下必须校验`ExchangeApiParam.userPhone`，订单完成后把手机号写入物流表并传给plus异业发放接口(来源:TRD-2026-H2-15-异业手机号模式,last_verified:2026-09-06)。
- [fin-point-mall-R012] `ExchangeOrderCommandApiImpl.submitExchange`:京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；风控范围已扩展至券包/寄件/健康问诊/读书/体检等五类权益，各权益独立降级开关与业务组白名单（见R019）(来源:TRD-2026-H1-20-京豆通uat风控+代码同步2026-11,last_verified:2026-11-02)。
- [fin-point-mall-R013] `AreaStockGatewayImpl.queryAreaStockStateGlobal`:ERP订单兑换校验库存状态时调用`AreaStockStateExport`查询区域库存，无货应在兑换校验/兑换接口拦截(来源:TRD-2025-Q3-17-ERP订单校验库存,代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal,last_verified:2026-09-06)。
- [fin-point-mall-R014] `ExchangeOrderCommandApi.submitExchange`:老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略(来源:TRD-2025-Q3-17-库存验资上线,代码已验证ExchangeOrderCommandApi.submitExchange,last_verified:2026-09-06)。
- [fin-point-mall-R015] `ActivityWareSliceUtil.buildStockSliceIdempotentKey`:库存分片幂等键按店铺、批次UUID和用户维度构造，回滚UUID需走同一幂等键模型防重复更新(来源:TRD-2025-Q4-更新库存幂等问题修复,代码已验证ActivityWareSliceUtil.buildStockSliceIdempotentKey,last_verified:2026-09-06)。
- [fin-point-mall-R016] `StockSliceRepositoryImpl`:库存缓存、已兑数量缓存和有货缓存使用`ActivityWareSliceUtil`统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径(来源:TRD-2025-Q3-23-库存架构升级,代码已验证StockSliceRepositoryImpl,last_verified:2026-09-06)。
- [fin-point-mall-R017] `PointGatewayImpl.rollBackScore`:新积分商城积分扣减回滚存在独立网关，取消/失败回滚需求需说明第二业务单号和回滚方向；本次增量：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE_ID+exchangeOrderId+"_BACK"。(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointGatewayImpl.rollBackScore+代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java:78#ScoreParamConverter 回滚参数转换,last_verified:2026-12-08)。
- [fin-point-mall-R018] `ExchangeOrderCommandApi.cancelExchange`:1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐(来源:TRD-2025-Q4-1_8plus需求,代码已验证ExchangeOrderCommandApi.cancelExchange,last_verified:2026-09-06)。

## [代码同步2026-11-fin-point-mall]

- [fin-point-mall-R019] `RiskControlService.checkRiskForSubmitExchange`：券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动太火爆啦没抢到"（P-7017）；每类权益有独立 DUCC 降级开关（默认不降级）和业务组白名单（默认 7007 生活服务包）；风控超时或异常一律放行不拦截；风控请求携带用户PIN、设备信息、首个真实IP（多IP逗号分隔取第一个）、手机号（有则传）和sku；本次增量：补充设备缺失新口径：deviceInfoDTO 为 null 时营销风控与 RCS 均不发起请求、直接放行并打 WARN；对象存在但 eid 为空仍请求风控；多 IP 仍取第一个。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:113#RiskControlService.checkRiskForSubmitExchange/checkRcsRisk,last_verified:2026-12-08)。
- [fin-point-mall-R020] `RiskServiceGatewayImpl.findRsTypeByExchangeWareType`：兑换商品类型映射风控营销资源类型——优惠券=1、京东商品=4、科技券=5、PLUS异业=6、PLUS券包=7、京东寄件=8、京东健康问诊=9、京东读书=10、爱康国宾体检=11；未映射的新权益类型会走风控异常放行（本次跳过风控不拦截），新增权益类型接入兑换时必须同步补映射(last_verified:2026-11-02)。
- [fin-point-mall-R021] `RiskServiceGatewayImpl.queryStrategy`：生活服务包业务组（DUCC 配置，默认7007）且兑换非优惠券商品时，风控查询走专用通道 plusPointTransaction，其余场景走 simple_activity 通道；调整生活服务包业务组配置时需同步维护各权益的风控业务组白名单(last_verified:2026-11-02)。
- [fin-point-mall-R022] `ActivityWareServiceImpl.buildExchangeLimitWareCacheKey`：活动与活动商品维度支持"每人每月/每人每年"限购，限购重置周期可配置（每月固定日、每年固定月日，精确到时分秒）；月/年限购次数按下单时间所属周期累计，取消兑换和存量回刷也用下单时间生成同一缓存key保证口径一致(last_verified:2026-11-02)。
- [fin-point-mall-R023] `ActivityServiceImpl.buildActivityLimitCacheKey`：活动限购类型为"绑定主活动限购"时，限购次数和月/年重置周期均按主活动的配置计算（子活动只作跳转引用），主活动不允许再嵌套绑定主活动，否则报错(last_verified:2026-11-02)。
- [fin-point-mall-R024] `UserCheckHandler.doCheck`：BPinPlus 业务组（DUCC 配置清单）兑换需同时满足"PLUS会员"和"Bpin企业购用户"双重资格，任一不满足拦截提单；plus 业务组会员身份校验前置到提单校验链；BPinPlus 业务下单 sendPay 按 Bpin/企业购/政企集中开票/电子普票规则打标（0元单与非0元单标识不同）(last_verified:2026-11-02)。
- [fin-point-mall-R025] `PointServiceImpl.rollbackDeductPointFromCancel`：ERP订单取消退积分时，店铺命中"无需积分回退"业务组配置（DUCC 配置，当前为plus/bplus业务组）且用户在下单时点PLUS有效期已中断，则不回滚积分（支付状态置为无需回滚）；有效期未中断或非命中业务组正常回滚(last_verified:2026-11-02)。
- [fin-point-mall-R026] `JdPassSubmitOrderGatewayImpl.writeCostInProductXML`：促销/京豆成本分摊信息仅京豆通业务组写入通下商品XML，非京豆通业务组跳过不写，成本分摊相关需求需先确认店铺业务组(last_verified:2026-11-02)。
- [fin-point-mall-R027] `PayCouponHandlerImpl.checkCanCancelRights`：白条券（科技券）订单取消前需验资——从商品扩展信息取白条活动ID调券系统取消验资接口，验资失败不允许取消；降级开关开启（DUCC 配置）或商品/活动ID缺失时默认允许取消(last_verified:2026-11-02)。
- [fin-point-mall-R028] `JdReadRightsHandlerImpl.checkReadingQualification`：配置在读书资格sku清单（DUCC 配置）中的商品兑换前需校验用户PLUS生活服务读书资格，校验不通过返回"当前读书兑换活动已结束"（P-3177）；清单外sku不校验(last_verified:2026-11-02)。
- [fin-point-mall-R029] `WareBusinessService.checkWareCustomProductModel`：PLUS异业商品在商品扩展信息中配置账号模式（8种：手机号-手机号/京东pin-京东pin/openId-openId/QQ号-QQ号/微信号-微信号/京东pin-openId/京东pin-手机号/手机号-京东pin），模式左侧决定按什么账号提单、右侧决定按什么账号履约；其中手机号-手机号模式强制传手机号（见R011）(last_verified:2026-11-02)。
- [fin-point-mall-R030] `CompareAddressEncryptJob.execute`：兑换订单物流地址敏感字段改为加密存储（新增密文字段），存量明文地址二阶段回填——先仅加密写入不清明文，定时比对密文一致后再清除明文并补加密其他字段；管理后台支持全量/分库分表/单条回填和仅查询回显模式，地址隐私类需求需沿用该分阶段口径(last_verified:2026-11-02)。
- [fin-point-mall-R031] `EncryptedDataValidator.validate`：加密数据验签支持用户PIN白名单（DUCC 配置），白名单内用户跳过验签，用于问题用户排查兜底(last_verified:2026-11-02)。
- [fin-point-mall-R032] `AreaCheckHandler.doCheck`：区域限购校验未通过时，命中特殊sku清单（DUCC 配置）的商品返回专用文案"当前地址尚未覆盖该服务"（P-8025），未命中返回通用区域限购错误(last_verified:2026-11-02)。

## [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R034] `JdPayCouponWareTypeRecoveryStrategy.supports`：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD_PAY_COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51#JdPayCouponWareTypeRecoveryStrategy.supports；fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/handler/CancelExchangeSagaExceptionHandler.java:90#CancelExchangeSagaExceptionHandler.validate,last_verified:2026-12-08)。
- [fin-point-mall-R036] `QueryBuilderConverter 时间窗口补齐`：订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84#QueryBuilderConverter 时间窗口补齐,last_verified:2026-12-08)。
- [fin-point-mall-R037] `JdPassSubmitOrderGatewayImpl.addStockParam`：通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:492#JdPassSubmitOrderGatewayImpl.addStockParam,last_verified:2026-12-08)。
- [fin-point-mall-R038] `OrderRightExpireGatewayImpl 权益过期终态校验`：权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRightExpireGatewayImpl.java:58#OrderRightExpireGatewayImpl 权益过期终态校验,last_verified:2026-12-08)。

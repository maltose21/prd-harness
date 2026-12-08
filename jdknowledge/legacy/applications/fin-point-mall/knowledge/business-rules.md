# fin-point-mall 业务规则（权威正文）

> 本文件为 BR 权威副本。domains/finance 注册表只保留索引指向此处。
> 来源：源码二次核验（~/jd-repos/fin-point-mall），2026-06 全量审计：33 条逐条对照代码，9 条补全/新增；2026-06-29 对抗复核：35/35 锚点类全解析，BR-14/46/50 按代码细化、BR-54 补 ES/SEP 写路径。
> 前缀 BR-FPM-（Fin Point Mall）：BR-SEP- 已被同源兄弟应用 jd-sep/point-shop-sep 占用，BR-MALL- 已被 jingbean_erp 占用，故本仓用 BR-FPM- 唯一标识。
> 锚点列只写 ClassName.method（不写行号，行号会随代码漂移）。京豆相关规则标 🟡 京豆消费侧。

## 兑换提交 Saga（submit_exchange）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-01 | 兑换提交为 8 步分布式事务：①创建订单→②扣库存缓存→③扣限购缓存→④扣积分→⑤加促销 token→⑥发权益→⑦删促销 token→⑧更新结果。整体策略=异步补偿(CompensateAsync)，重试 0、失败最大 1；末步⑧更新结果单独标 Retry | SagaStateMachineFactory.buildSubmitStateMachine | 高 |
| BR-FPM-44 | 兑换 ERP 订单提交成功后生成支付链接失败不致整单失败：兑换单已成功，仅返回特定错误码提示去详情重发支付（不抛错） | ExchangeOrderDomainService.submitExchange | 高 |
| BR-FPM-45 | 兑换提交业务失败时按自定义关键词打点（错误码/店铺/wareId/类型/pin/业务id），触发问题商品自动下架监控 | ExchangeOrderDomainService.dontMonitorWareAutoDown | 高 |
| BR-FPM-46 | 兑换单号由分布式序列按 userPin 生成，全局唯一；Saga txId 前缀=10000(提交)/10002(取消)/10004(库存)+兑换单号(+时间戳)；注：库存同步 Job 实际复用 SUBMIT_EXCHANGE(10000) 前缀生成 txId，10004(sync_stock) 仅声明未用，属代码遗留 | ExchangeOrderDomainService.submitExchange；SagaTxEnum.getTxId；SyncStockJob.syncStockWithSaga | 高 |
| BR-FPM-17 | 兑换单状态机 9 态：兑换中1/兑换成功2/兑换失败3/失败已回滚4/取消中5/已取消6/待支付7/核销过期8/已发货9；代码提供 isStatusSuccess(2)/isStatusCanceled(6)/isStatusFailed(3)/isStatusCancelProcessing(5) 四个判定方法（无 isStatusExpire），核销过期8 仅为历史数据存量值 | ExchangeOrderStatus.isStatusSuccess/isStatusCanceled/isStatusFailed/isStatusCancelProcessing | 高 |

## 幂等（idempotent）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-04 | 前置校验严格固定 16 步顺序（参数→限流→防重复提交→店铺→区域黑名单→活动→活动商品→幂等→用户→商品→运费→库存→兑换限制→积分余额→混合支付→权益预检），按 @CheckStep 注解+预定义 stepOrder 组装单向责任链 | ExchangeOrderCheckChainFactory.init | 高 |
| BR-FPM-05 | 🟡 幂等键=用户 pin+店铺 shopId+请求 requestId；命中历史兑换单则置 REPEAT_REQUEST 错误码、上层直接返回原单（不报错），实现"重复提交即原样返回"，保护京豆不被重复扣减 | IdempotentCheckHandler.doCheck；ExchangeOrderDomainService.submitExchange | 高 |
| BR-FPM-06 | 幂等校验支持 DUCC 降级：isDegradeIdempotent 为真时直接返回校验通过（放行） | IdempotentCheckHandler.doCheck | 高 |
| BR-FPM-07 | 优惠券类兑换需用优惠券侧 UUID 生成 couponRequestId，否则券侧无法保证幂等 | ExchangeOrderDomainService.submitExchange | 高 |
| BR-FPM-47 | 兑换单 DB 兜底幂等双唯一键：(user_pin,shop_id,request_id) 与 (user_pin,shop_id,old_exchange_id) | init.sql:uniq_fin_exchange_order_user_pin/_old | 高 |

## 京豆/积分扣减·回滚（point_consume）🟡 京豆消费侧

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-08 | 🟡 积分扣减经 PointGateway 调京豆 JSF consumeBeans（消费语义）；扣减失败码：0003=积分不足、0004=已兑换过(重复)、其他=系统错误。底层 RPC 成功判定=返回码∈{SUCCESS,REPEAT,ROLLED_BACK_TRANSACTION} 且 data 非空 | DeductUserPointActionImpl.convertResultCode；PointGatewayImpl.isRPCResultSuccess | 高 |
| BR-FPM-09 | 🟡 积分扣减补偿：若扣减结果未知(异常/超时/宕机，deductPointResult 为空)先反查；反查成功才回滚，已知失败则不回滚直接返回成功 | DeductUserPointActionImpl.compensate | 高 |
| BR-FPM-10 | 🟡 权益取消成功且标记"无需补偿"时跳过积分回滚补偿：skipCompensate 由 cancelRights 结果的 needCompensate 取反决定（结果/data 为空均按需补偿） | DeductUserPointActionImpl.compensate；SubmitSagaContextHelper.skipCompensate | 高 |
| BR-FPM-15 | 🟡 积分操作状态机 7 态：无需扣减0/待扣减1/扣减失败2/已扣减3/待回滚4/已回滚5/无需回滚6；needOptScore≠0 才需操作 | ScoreOptStatusEnum | 高 |

## 兑换取消与逆向（cancel_reverse）🟡 京豆消费侧回滚

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-02 | 兑换取消为 6 步补偿事务：①取消中→②取消权益→③回滚积分→④回滚限购缓存→⑤回滚库存缓存→⑥已取消，2-6 步每步标 Retry，整体=异步补偿、重试 0、失败最大 1 | SagaStateMachineFactory.buildCancelStateMachine | 高 |
| BR-FPM-11 | 🟡【逆向语义·关键】取消回滚类型两值：ALL(0)=回滚积分+作废权益；ONLY_ROLLBACK_BEANS(1)=只回滚积分不作废权益；合法值仅 {0,1}，其余为 UN_KNOW(-1) | RollBackTypeEnum.ALLOWED_TYPES | 高 |
| BR-FPM-12 | 🟡"仅回滚积分"(rollbackType=1) 必须命中 DUCC 配置的店铺→商品类型白名单(getShopExchangeWareIdMap)，否则报 CANCEL_ROLLBACK_TYPE_NOT_HIT_ERROR 拒绝 | CancelExchangeOrderCheckHandler.doCheck；DuccGateway.getShopExchangeWareIdMap | 高 |
| BR-FPM-13 | 🟡"仅回滚积分"时取消权益步骤直接构造成功结果返回、不实际作废权益 | CancelRightsActionImpl.action | 高 |
| BR-FPM-14 | 🟡 ERP 订单取消退款回滚积分特殊链路（按支付表 point_status 分流）：①"已扣减(3)"→PLUS 业务组且 PLUS 有效期中断→置"无需回滚(6)"改支付表、不退积分；非 PLUS 或有效期正常→调回滚网关退积分。②"无需回滚(6)"→仍调回滚网关(rollbackPoint)但底层按状态不实际退、仅推进改单为已取消。③其他状态→纯无操作直接置成功。④支付信息缺失/店铺分组缺失→失败返回。非 ERP 单直接 rollbackPoint | PointServiceImpl.rollbackDeductPointFromCancel；PointServiceImpl.rollbackPoint | 高 |
| BR-FPM-16 | 仅"已扣减(3)"或"无需扣减(0)"积分状态允许取消 | ScoreOptStatusEnum.canCannel；CancelExchangeOrderCheckHandler.doCheck | 高 |
| BR-FPM-18 | 取消前置校验：取消中/已取消订单不可再取消（幂等拦截，报 EXCHANGE_CANCEL_ERROR） | CancelExchangeOrderCheckHandler.doCheck | 高 |
| BR-FPM-19 | 跨店越权防护：兑换单 shopId 与请求 shopId 不一致→拒绝（PERMISSION_DENIED） | CancelExchangeOrderCheckHandler.doCheck | 高 |
| BR-FPM-20 | ERP 订单不可被用户主动取消，仅允许 MQ 消息触发(allowErpCancel)，否则报 ERP_CANNOT_CANCEL | CancelExchangeOrderCheckHandler.doCheck | 高 |
| BR-FPM-21 | 取消接口用兑换单 id 作分布式锁(过期 1 秒)防快速重复点击；获取失败报 REQUEST_TOO_QUICK | CancelExchangeOrderCheckHandler.tryLock | 高 |
| BR-FPM-22 | 取消前调用权益侧 checkCanCancelRights，权益不可取消则整单拒绝；异常时兜底返回"不可取消"(success=true 但 data=false)，上层按 data≠true 判定为不可取消→整单拒绝（fail-closed，非放行） | CancelExchangeOrderCheckHandler.doCheck；RightsServiceImpl.checkCanCancelRights | 高 |
| BR-FPM-49 | ➕ 取消资格按状态×商品类型分流：ERP 单非已取消即可取消；WAIT_PRODUCE 看商品类型 canCancel；PRODUCE_SUCCESS 看类型"仅成功后可取消"，但 PLUS 店铺的自营市场券(SELF_MARKET)成功后允许取消；取消校验链仅 2 步(参数→兑换单校验)，幂等步已注释关闭 | ExchangeOrderQueryDomainService.isCheckWareAndExchangeStatus；CancelExchangeOrderCheckChainFactory | 高 |

## 库存（stock）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-03 | 库存同步为独立 Saga：先置日志"处理中"(start, CompensateAsync)→更新缓存→更新 DB→批量置"已处理"，整体 Retry、重试 0 | SagaStateMachineFactory.buildSyncStateMachine | 高 |
| BR-FPM-30 | 库存按 activityWareId 是否 needSlice 走两条预占路径：分片预占 / 普通预占（应对秒杀高并发） | StockCheckHandler.doCheck | 高 |
| BR-FPM-31 | 快递配送(EXPRESS)的 ERP 订单额外做区域库存校验，无区域库存则拒绝(AREA_STOCK_NOT_SUPPORT)；非快递或非 ERP 跳过 | StockCheckHandler.doCheck | 高 |
| BR-FPM-32 | 库存异步落库按操作类型聚合增减：扣减(DEDUCT)=-1、补偿扣减(COMPENSATE_DEDUCT)=+1、回滚(ROLLBACK)=+1，按 activityWareId 聚合 | SyncStockJob.createFactorMap/aggregateAndEnrichStockStats | 高 |
| BR-FPM-33 | 库存同步 Job 按分库维度加分布式锁(过期 120 秒)，获取失败跳过本库，多库并发处理；await 超时则主流程不再等待并业务告警 | SyncStockJob.processDbGroup/execute | 高 |

## 限购（limit）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-23 | 双维度限购：活动商品级 + 活动级分别建缓存 key 计数校验，任一超限即拒绝(BEYOND_LIMIT_COUNT)；商品日限第三维度已注释停用 | ExchangeLimitCheckHandler.doCheck | 高 |
| BR-FPM-24 | 限购 cacheKey 写入上下文(ACTIVITE_WARE/ACTIVITY)供后续扣减 Action 复用；JIMDB 计数 + DB 备份 | ExchangeLimitCheckHandler.doCheck | 高 |
| BR-FPM-48 | 限购表唯一约束 (user_pin, limit_key) 保证同维度计数唯一 | init.sql:uniq_fin_exchange_order_limit_user_pin | 高 |

## 混合支付（mix_pay）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-25 | 混合支付仅对 ERP 实物(SKU)非零元单校验应付：应付=商品价+运费+税费−券−PLUS 运费减免；混合支付占比走 mixPayGateway 校验 | MixPayCheckHandler.checkERPNonZeroOrderPayMoney/checkPayMoney | 高 |
| BR-FPM-26 | 系统不支持 0 元单：应付金额≤0 抛 PAY_MONEY_IS_ZERO | MixPayCheckHandler.checkPayMoney | 高 |

## 权益发放（rights）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-27 | 权益按商品类型路由 Handler(9 个：优惠券/券包/ERP/体检/寄件/JdHealth/读书/支付券/PLUS异业)；找不到适配器抛异常（强约束类型必须注册） | RightsHandlerFactory.getInstance；RightsServiceImpl.sendRights | 高 |
| BR-FPM-28 | 权益发放补偿达到最大重试次数(MAX_TRY_TIMES_ERROR)后视为成功、停止重试（避免无限补偿） | SendRightsActionImpl.compensate | 高 |
| BR-FPM-29 | 权益发放补偿异常/超时(结果空)先反查发放结果再决定补偿；发放成功才作废、发放失败直接置成功放行积分回滚 | CouponHandlerImpl.compensateRights | 高 |
| BR-FPM-50 | ➕ 优惠券预校验风控两级：按 DUCC 活动商品风控等级表(queryActivityWareIdRiskLevelMap)，命中该 activityWareId→走 RCS 风控(返回值<riskLevel 才放行)，未命中/表空→走营销风控(策略含"risk"即拦截)；两路均无 DUCC 降级开关，但接口异常/空返回时默认放行(fail-open)；最后做优惠券验资(仅自营市场券 SELF_MARKET 真正调用，其余直接通过) | CouponHandlerImpl.preVerify/checkCoupon；RiskControlService.checkRiskForSubmitExchange/checkRcsRisk | 高 |

## 用户校验（user_check）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-34 | PLUS 业务组用户必须是 PLUS 会员否则拒绝(USER_PLUS_CHECK_FAIL)；会员组或 PLUS 组才查 PLUS 信息 | UserCheckHandler.doCheck | 高 |
| BR-FPM-35 | 实名校验：支持 ERP 且非 POP-CRM 业务组、或商品开启实名标志位时才校验，校验不过拒绝(REAL_NAME_VERIFICATION_ERROR) | UserCheckHandler.doCheck | 高 |
| BR-FPM-36 | 人群包限制：ENABLE=仅人群内可兑、DISABLE=人群内不可兑；接口失败按配置文案拒绝 | UserCheckHandler.checkExchangeRestriction | 高 |
| BR-FPM-37 | 人群包校验受 DUCC 开关 isCheckPinGroupSwitch 与商品标志位 EXCHANGE_RESTRICTION 双重控制，任一关则放行 | UserCheckHandler.checkExchangeRestriction | 高 |

## 兑换商品类型（ware_type）🟡 含京豆类型

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-38 | 兑换商品类型 27 种（code 范围 1~30，4/5/9 跳号），每种带"是否可取消"三态：可取消/不可取消/仅成功后可取消 | ExchangeWareTypeEnum；CanCancelEnum | 高 |
| BR-FPM-39 | 🟡 京豆作为兑换商品类型 JING_BEAN=18，属自定义商品(se_ware_custom)、不可取消、走 SEND_JING_BEAN 生产任务发放（此处京豆是被兑换的商品，非被消费的积分） | ExchangeWareTypeEnum.JING_BEAN/isJingbean | 高 |
| BR-FPM-40 | "仅成功后可取消"类型共 7 种：寄件(24)/问诊(25)/读书(26)/体检(27)/科技券(28)/PLUS异业(29)/PLUS券包(30) | ExchangeWareTypeEnum.canCancelExchangeOnSuccess | 高 |

## ERP 订单 MQ（erp_mq）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-FPM-41 | ERP 订单 MQ 消费前先按 sendPay 调 checkSep 判定是否积分商城渠道，非本渠道直接跳过 | ErpOrderRefundListener.consumeMessage；ErpOrderCancelListener；ErpOrderCompleteListener | 高 |
| BR-FPM-42 | ERP 退款仅处理"退款成功"(refundStatus=13) 的消息，其余忽略 | ErpOrderRefundListener.consumeMessage | 高 |
| BR-FPM-43 | 权益过期 MQ 驱动"核销过期"处理：按 兑换 id+pin 调过期网关 doOrderRightExpire | RightExpireListener.consumeMessage | 高 |
| BR-FPM-51 | ➕ 支付对账消息确认支付完成需同时满足：confirmType∈{createDue,createPay}、confirmResultType∈{full,exceed}、lastOrderBankStatus∉{4,5}，且订单号命中积分商城缓存；通过 DUCC 限速器 PAY_DUIZHANG_MQ_CONSUMER 限流(默认 1000/s) | ErpOrderReconciliationListener.consumeMessage；DuccRateLimiter | 高 |
| BR-FPM-52 | ➕ POP/自营出库 MQ 驱动状态→已发货：解析 sendPay 渠道过滤，提取物流公司编号+运单号回写兑换单 | ErpOrderPopOutStorageListener.consume；ErpOrderSelfMarketOutStorageListener | 中 |
| BR-FPM-53 | ➕ ES 兑换单查询数据一致性靠定时对账 Job：分片对比 ES 与 DB 兑换单（2000/页），不一致触发业务告警 | CompareExchangeDataJob.execute；ShardedCompareEsDataJob | 中 |
| BR-FPM-54 | ➕ 兑换单写入 ES 走 binlake MQ 驱动：监听兑换单/支付表变更按 user_pin+exchange_order_id 同步至 ES；另有 SEP 数据同步监听按 old_exchange_id 加分布式锁回写，两者经统一同步网关 | FinExchangeEsSyncListener.consumeMessage；SepDataSyncListener.consumeMessage；SyncDataGateway.syncExchangeEs | 高 |

---

## 京豆消费侧价值小结（对京豆知识库）

> 本仓不持有京豆 SoT；以下为「京豆消费侧实证」，可作 domains/finance 跨应用规律佐证（不入 core）。

- **消费幂等实证**（消费写类骨架 SN/E6）：请求 id 维度幂等 + DB 双唯一键兜底（BR-FPM-05/47）+ 积分扣减补偿反查（BR-FPM-09）+ 京豆 RPC 把 REPEAT/ROLLED_BACK 也视为成功（BR-FPM-08，天然抗重复）。
- **逆向语义辨别**：本仓 rollbackType 的"回滚积分 vs 作废权益"二分（BR-FPM-11/12/13）是**京豆消费侧回滚**（撤销本次扣减），与京豆域 reverseChargeback(逆向退豆，按有效期补偿新发) 不同语义；ERP 退款 PLUS 有效期中断"无需回滚"(BR-FPM-14) 是消费侧特例。引用 domains/finance/knowledge/reverse-semantics.md 的三语义闸时须区分本仓属"回滚"分支。
- **京豆双重身份实证**：①可消费积分（BR-FPM-08，经京豆 JSF consumeBeans 扣减）；②可兑换商品类型 JING_BEAN=18（BR-FPM-39，经 SEND_JING_BEAN 发放）。

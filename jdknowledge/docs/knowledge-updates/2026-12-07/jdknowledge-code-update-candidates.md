# jdknowledge 已登记代码仓新增量候选更新包

> 只读候选，未回写项目。分析基线为给定 HEAD 旧提交至 origin/master 新提交；7 仓 origin/release 均与 origin/master 相同，无额外 release 差集。asset / asset-shop 继续 BLOCKED，不作推断。

## 范围与规模

| 仓库 | 域 | 文件 | 业务 | 基建 | 测试 | +行 | -行 |
|---|---|---:|---:|---:|---:|---:|---:|
| fin-point-mall | mall | 55 | 48 | 5 | 2 | 3061 | 41 |
| jd-sep | sep | 49 | 39 | 6 | 4 | 1371 | 53 |
| jifen-soa | finance | 20 | 18 | 2 | 0 | 1084 | 20 |
| jingbean_erp | budget | 7 | 3 | 4 | 0 | 20 | 7 |
| marketingbeans | finance | 8 | 6 | 1 | 1 | 249 | 7 |
| newadmin.jpos | finance | 216 | 200 | 6 | 10 | 17562 | 279 |
| newsoa.jpos | jobs | 115 | 99 | 10 | 6 | 7716 | 113 |
| **合计** | — | **470** | **413** | **34** | **23** | **31063** | **520** |

完整审读 diff 共 38074 行，范围含 558 个提交（含合并提交）；最终有效代码差异以 target commit 的累计 diff 为准。JSON 的 changed_files.by_repo[].files 保留全部 470 个文件的状态、增删行和业务/基建/测试分类。

## System facts 候选

共 57 条：新增 48，更新既有 7，duplicate 不改 2。所有条目均为 code_verified 候选，建议 last_verified=2026-12-07；尚未写文件或重建 L0 索引。

### fin-point-mall（11 条）

#### fin-point-mall-R033 · add · business

- 目标：`applications/fin-point-mall/system_facts/capabilities.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。
- 代码证据：
  - `fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/api/impl/ExchangeOrderRecoveryApiImpl.java:47`，ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions — findStuckSagaTransactions 查询入口；同类 79/94/106/118 行分别提供 handleSingleTx/handleSingleDb/handleDynamicDb/handleAllDb。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R034 · add · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD_PAY_COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。
- 代码证据：
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51`，JdPayCouponWareTypeRecoveryStrategy.supports — supports 仅返回 JD_PAY_COUPON == wareType；70-74 行更新订单及 Saga 状态。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/handler/CancelExchangeSagaExceptionHandler.java:90`，CancelExchangeSagaExceptionHandler.validate — 仅 isStatusCancelProcessing 的订单允许恢复。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R035 · add · business

- 目标：`applications/fin-point-mall/system_facts/events.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL_EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。
- 代码证据：
  - `fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:33`，ExceptionExchangeOrderSagaAutoRecoveryJob.execute — 按 shardTotal/shardIndex 调 handleDynamicDb。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:193`，ExchangeOrderRecoveryDomainService.handleDbGroups — 扫描设置 stuckDuration、pageSize=50、bizType=CANCEL_EXCHANGE；246 行按重试次数过滤。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694`，DuccGatewayImpl.isRetryCountOver/getStuckDuration — retryCount > 配置值；配置或 stuckDuration 为空时返回 3600。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R036 · add · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。
- 代码证据：
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84`，QueryBuilderConverter 时间窗口补齐 — 89-93 行分别按 createdTo、当前时间、createdFrom 补三个月窗口。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R037 · add · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。
- 代码证据：
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:492`，JdPassSubmitOrderGatewayImpl.addStockParam — 494 行开关关闭跳过；504 行写 canLocateQqdSite=0；方法注释说明全业务组/订单类型。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R038 · add · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。
- 代码证据：
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRightExpireGatewayImpl.java:58`，OrderRightExpireGatewayImpl 权益过期终态校验 — 58-68 行按订单失败、HAS_ROLL_BACK、HasRollBack、NoNeedRollBack 跳过。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R039 · add · infrastructure

- 目标：`applications/fin-point-mall/system_facts/common-risks.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：订单状态与 Saga 状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeException 触发事务失败，避免调用方把部分更新当成功。
- 代码证据：
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/transaction/service/impl/TransactionOrderServiceImpl.java:83`，TransactionOrderServiceImpl.updateOrderStatus — 83-85 行更新失败构造错误并抛 RuntimeException。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R040 · add · business

- 目标：`applications/fin-point-mall/system_facts/events.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga_execute_plan 当前索引关联 saga_action_record 获取 actionName；终态或缺记录时返回空并跳过恢复。
- 代码证据：
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/transaction/repository/impl/TransactionRepositoryImpl.java:109`，TransactionRepositoryImpl.findRetryNodeByTxId — 终态先排除，查询执行计划和动作记录后返回 actionName。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R017 · update · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：既有卡只说明取消/失败回滚需说明第二业务单号和回滚方向，未写第二业务单号具体格式。
- 新结论：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE_ID+exchangeOrderId+"_BACK"。
- 代码证据：
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java:78`，ScoreParamConverter 回滚参数转换 — param.setBusinessBill1(EXCHANGE_ID + exchangeOrderId + "_BACK")。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R019 · update · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：既有卡说明风控携带设备信息、真实 IP 等，异常放行；未明确设备信息对象完全缺失的处理。
- 新结论：补充设备缺失新口径：deviceInfoDTO 为 null 时营销风控与 RCS 均不发起请求、直接放行并打 WARN；对象存在但 eid 为空仍请求风控；多 IP 仍取第一个。
- 代码证据：
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:113`，RiskControlService.checkRiskForSubmitExchange/checkRcsRisk — 113/147 行设备对象为 null 时分别跳过营销风控与 RCS 并 return true。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）

#### fin-point-mall-R025 · duplicate · business

- 目标：`applications/fin-point-mall/system_facts/business-rules.md`
- repo / commit：`fin-point-mall` / `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`
- 旧结论：既有卡已说明命中无需回退业务组且下单时 PLUS 有效期中断则不回滚，未中断/非命中正常回滚。
- 新结论：核心业务结论不变；本次仅将 plusValidity 返回值扩展为携带出入参的 GatewayResult，并在无需回滚结果中保留排查凭证，无需改卡。
- 代码证据：
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/point/service/impl/PointServiceImpl.java:76`，PointServiceImpl.rollbackDeductPointFromCancel — Boolean.FALSE 仍决定 NoNeedRollBack；85-86 行仅追加 operationParam/operationResult。（commit `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e`）
- 备注：重复事实，不改。

### jd-sep（8 条）

#### jd-sep-R040 · add · business

- 目标：`applications/jd-sep/system_facts/business-rules.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留 Processing。
- 代码证据：
  - `jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114`，ActivityWareInventoryServiceImpl.retryStockJob — 117 行 Fail→Processing 抢占；120 行未抢到返回 null；131-137 行执行及异常回写失败。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）
  - `jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:238`，ActivitySupplementRecordMapper.claimForRetry — 按 id、businessType、expectStatus 条件更新，影响 0 行表示不可重试。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R041 · add · business

- 目标：`applications/jd-sep/system_facts/events.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。
- 代码证据：
  - `jd-sep:jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ActivityWareEsSyncHandler.java:48`，ActivityWareEsSyncHandler.onMessage — 48-63 行按业务键 LinkedHashMap 覆盖并仅消费最后消息。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）
  - `jd-sep:jd-sep-es/src/main/java/com/jd/sep/es/service/impl/ActivityWareEsServiceImpl.java:396`，ActivityWareEsServiceImpl.saveOrUpdate — 396-398 行 retry=10、detectNoop=true；412-413 行 CONFLICT 直接返回。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R042 · add · business

- 目标：`applications/jd-sep/system_facts/capabilities.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。
- 代码证据：
  - `jd-sep:jd-sep-web-man/src/main/java/com/jd/sep/man/api/controller/pointmall/ExchangeOrderRecoveryController.java:61`，ExchangeOrderRecoveryController — 73-84 行分页上限并调用 findStuckSagaTransactions；120-130 行 handleSingleTx 调 fin-point-mall。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R043 · add · business

- 目标：`applications/jd-sep/system_facts/business-rules.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。
- 代码证据：
  - `jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:338`，JdPaasSubmitOrderServiceImpl.addStockParam — 339 行开关关闭返回；348 行写 canLocateQqdSite=0。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R044 · add · business

- 目标：`applications/jd-sep/system_facts/business-rules.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。
- 代码证据：
  - `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:530`，ShopHandlerUtilService.cleanExtInfoOnRestrictionOff — 533/537 行处理 null/开启，546 行删除 exchangeRestriction；空值关闭返回空 Map。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）
  - `jd-sep:jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:330`，ActivityWare.extInfo — API 模型新增 extInfo。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R045 · add · business

- 目标：`applications/jd-sep/system_facts/business-rules.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：通用商品分页列表 pageSize 超过 50 直接报“分页大小不支持”；批量转换按 businessType+categoryId 做类目缓存，避免同类目重复查询。
- 代码证据：
  - `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:71`，WareCommonQueryListHandler.checkParam/doProcess — pageSize>50 抛 ERROR_CODE_PAGE_SIZE；50-51 行使用 categoryCache。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R027 · update · business

- 目标：`applications/jd-sep/system_facts/business-rules.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：既有卡已写批量创建校验与 uuid 防重，但未明确防重占用发生在业务校验前后。
- 新结论：补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非法参数消耗防重标识，修正后重提不再被误判为重复。
- 代码证据：
  - `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobBatchAddHandler.java:87`，ActivityWareInventoryJobBatchAddHandler.doProcess — 87 行 repeatCheck 位于活动/商品/时间窗校验之后。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

#### jd-sep-R029 · update · business

- 目标：`applications/jd-sep/system_facts/business-rules.md`
- repo / commit：`jd-sep` / `0fc07665df029cd8dbaffa8e94ed09423e79f54d`
- 旧结论：既有卡已有执行结果分页及商品/活动/时间范围过滤，未登记状态筛选。
- 新结论：补充执行结果页可按 Processing/Success/Fail 状态过滤，空值查全部，其他值显式报参数错误；SQL 总数与列表使用同一状态条件。
- 代码证据：
  - `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:99`，ActivityWareInventoryJobResultPageHandler.checkStatus — 99/106 行校验状态枚举并下传查询。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）
  - `jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:323`，ActivitySupplementRecordMapper.resultPage — 323/352 行分别为总数与列表追加 status 条件。（commit `0fc07665df029cd8dbaffa8e94ed09423e79f54d`）

### jifen-soa（5 条）

#### jifen-soa-R020 · add · business

- 目标：`applications/jifen-soa/system_facts/data-model.md`
- repo / commit：`jifen-soa` / `3d7f56006d3974bc1fcf726529f342aecba02ae1`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。
- 代码证据：
  - `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5`，EJoyskyPermissionType — 5-15 行定义七类权限表单。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）
  - `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13`，UserStatusEnums — 13-23 行三态。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）
  - `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/ProcessTypeEnum.java:10`，ProcessTypeEnum — 10-11 行 APPLY/APPROVAL。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）

#### jifen-soa-R021 · add · business

- 目标：`applications/jifen-soa/system_facts/data-model.md`
- repo / commit：`jifen-soa` / `3d7f56006d3974bc1fcf726529f342aecba02ae1`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL_EXTENSION=36。
- 代码证据：
  - `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:259`，ActivityRule 延期字段 — 259-265 行定义 applyEndDate/startDate/endDate，43 行 activityId。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）
  - `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:56`，LogOperateType.POOL_EXTENSION — POOL_EXTENSION(36,"豆池延期")。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）

#### jifen-soa-R022 · add · business

- 目标：`applications/jifen-soa/system_facts/data-model.md`
- repo / commit：`jifen-soa` / `3d7f56006d3974bc1fcf726529f342aecba02ae1`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD_BEAN_USE 与 SHIELD_RETURN_BEAN。
- 代码证据：
  - `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ShieldApprovalLog.java:40`，ShieldApprovalLog — 40-54 行审批状态、shieldType、processType 字段。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）

#### jifen-soa-R023 · add · business

- 目标：`applications/jifen-soa/system_facts/business-rules.md`
- repo / commit：`jifen-soa` / `3d7f56006d3974bc1fcf726529f342aecba02ae1`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数>50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充三级/四级部门，部门为空不阻断创建。
- 代码证据：
  - `jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/jingbean/jsf/impl/JingBeanPoolJsfRPCImpl.java:236`，JingBeanPoolJsfRPCImpl.buildErpDept — 236-253 行按 A-B-C、B-C、C、null 降级；123 行写入请求。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）
  - `jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/erp/impl/ErpServiceImpl.java:83`，ErpServiceImpl.getUserDepartmentByErp — 83-88 行补充三级、四级部门。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）

#### jifen-soa-R024 · add · business

- 目标：`applications/jifen-soa/system_facts/business-rules.md`
- repo / commit：`jifen-soa` / `3d7f56006d3974bc1fcf726529f342aecba02ae1`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。
- 代码证据：
  - `jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/copywriter/impl/ExpireUserAttributeServiceImpl.java:51`，ExpireUserAttributeServiceImpl 空规则处理 — 51-53 行 expiredRules==null 时返回 response。（commit `3d7f56006d3974bc1fcf726529f342aecba02ae1`）

### jingbean_erp（1 条）

#### jingbean_erp-R012 · add · business

- 目标：`applications/jingbean_erp/system_facts/data-model.md`
- repo / commit：`jingbean_erp` / `518a08920beffbbaa99c23bc6e8f518d92e22084`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。
- 代码证据：
  - `jingbean_erp:jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:67`，ModifyBusinessAccountsReq.erpDept — 67 行新增字段，149-153 行访问器。（commit `518a08920beffbbaa99c23bc6e8f518d92e22084`）
  - `jingbean_erp:jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:438`，JingbeanManagerServiceImpl 修改业务账户 — businessAccount.setErpDept(req.getErpDept())。（commit `518a08920beffbbaa99c23bc6e8f518d92e22084`）
  - `jingbean_erp:jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174`，BusinessAccount.xml — 174-177 行 INSERT 写 ErpDept；232-233 行动态 UPDATE。（commit `518a08920beffbbaa99c23bc6e8f518d92e22084`）

### marketingbeans（1 条）

#### marketingbeans-R035 · add · business

- 目标：`applications/marketingbeans/system_facts/business-rules.md`
- repo / commit：`marketingbeans` / `10fea262e5793ade09c6af769cc4635abf0c7273`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 _origin/_target 7 字符，兼容 _BACK(5) 与 _EX(3)；拒绝日志补 reason/charLen/max 等诊断信息。
- 代码证据：
  - `marketingbeans:marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:76`，Constants.TRANSACTION_CODE_LENGTH_MAX — 76-80 行说明后缀余量并将上限改为 93。（commit `10fea262e5793ade09c6af769cc4635abf0c7273`）
  - `marketingbeans:marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:637`，IncomeServiceImpl.isIllegalParameters — 637-640 行改用 String.length() 并记录超长原因；AbstractConsumeService 515、ChargeBackServiceImpl 738、RollBackServiceImpl 439、NormalConsumeServiceImpl 同规则。（commit `10fea262e5793ade09c6af769cc4635abf0c7273`）

### newadmin.jpos（18 条）

#### newadmin.jpos-R023 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:381`，ActivityRiskApplicantServiceImpl.submitActivityApplicant — 387-398 行在途、角色互斥和续期窗口校验，后续区分 APPLY/RENEW。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387`，ActivityRiskApprovalServiceImpl.submitActivityRiskApprover — 401-406 行审批人侧互斥与续期窗口，后续区分 APPLY/RENEW。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R024 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:427`，ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel — 427 行起执行记录、在途、到期与取消类型校验，523/566 行校验活动归属和接收人权限。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:438`，ActivityRiskApprovalServiceImpl.revokeActivityRiskApprover — 438 行起仅允许 APPROVER_PERMISSION_CANCEL 并做在途/到期校验。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R025 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:213`，ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval — 213-224 行新增时收集申请人并事务写入；347-355 行按新增/移除部门同步。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R026 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：风控审批人存量 Excel 导入按清单维护部门与申请人关系：清单内在职审批人续期一年，清单外在职置注销、离职置无效并移除申请人关联；存量申请人在职置有效且续一年，离职置无效。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/risk/impl/RiskServiceImpl.java:58`，RiskServiceImpl.batchImportRiskApproval — 58-89 行导入主流程；83 行记录清单规则，126 行同步关系，243/273 行计算一年有效期。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R027 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。
- 代码证据：
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/InterfaceActivityActionApi.java:700`，InterfaceActivityActionApi.delayActivityParamVerification — 700 行起校验必填/顺序，757-769 行最多一年且严格晚于原结束。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:2499`，ActivityServiceImpl.delayActivity — 2499 行起仅进行中、非审批中活动可提交 JoySky。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R028 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆入口展示需同时满足总开关、业务类型白名单、ADD 发豆权限和活动灰度；展示后非进行中或审批中置灰。追加下线开关开启时同业务类型中转活动不展示追加且新老服务端入口均拒绝。
- 代码证据：
  - `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:100`，ActivityHelper.checkTargetIssueApplyCapability/resolveTargetIssueDisableReason — 100 行起展示条件；142 行起非进行中/审批中置灰；59 行起追加下线判定。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityActionApi.java:437`，ActivityActionApi.appendBean — 437 行附近在服务端拒绝中转活动追加。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R029 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆申请要求活动存在、绑定有效豆池且能力开放；名单非空且不超配置上限，逐行 PIN/豆数与单笔阈值为服务端校验，总豆数与前端值不一致即拒；活动锁内拒绝已有在途批次并在余额不足或查询异常时拒绝受理。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:123`，TargetIssueApplyServiceImpl.submitApply — 123-159 行完整受理链；212 行名单校验；254 行锁内在途/余额/主记录；280 行余额查询异常按 0 拒绝。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R030 · add · infrastructure

- 目标：`applications/newadmin.jpos/system_facts/common-risks.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆三层提交防重：submitToken 通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-closed；applyNo=JS-yyyyMMdd-5 位日序列、序列异常即拒；活动锁默认 10s、抢锁失败即拒、释放前比对 value。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueSubmitTokenHelper.java:55`，TargetIssueSubmitTokenHelper.tryAcquire — 55-77 行空 token/异常拒绝，count>1 判重。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueApplyNoGenerator.java:45`，TargetIssueApplyNoGenerator.generate — 45-69 行日期序列、99999 上限及 17 位自检。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueActivityLockHelper.java:52`，TargetIssueActivityLockHelper.tryLock/unlock — 52 行抢锁；88-103 行释放前比对锁值。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R031 · add · business

- 目标：`applications/newadmin.jpos/system_facts/data-model.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3 已完成/4 已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责申请与名单写入，执行状态和发放结果由 newsoa.jpos 回写。
- 代码证据：
  - `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueApplyStatus.java:27`，ETargetIssueApplyStatus — 27-47 行五状态及在途集合。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueDetailStatus.java:17`，ETargetIssueDetailStatus — 17-23 行三态。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R032 · add · business

- 目标：`applications/newadmin.jpos/system_facts/events.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:317`，TargetIssueApplyServiceImpl 落库与补偿 — 317-346 行明细/审批失败均补偿，450 行补偿置终止+逻辑删。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/TargetIssueJoySkySubmitServiceImpl.java:470`，TargetIssueJoySkySubmitServiceImpl.saveProcessInstanceId2Db — 470 行起回写 target_issue_apply 与活动流程映射，并记录活动日志。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R033 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用 500 行游标分页。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:60`，TargetIssueDetailQueryServiceImpl — 60 行起分页/归属/同条件 COUNT；111 行 pageSize 截断；209 行做行转换；231 行起按 500 条记录游标导出。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R034 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueStatServiceImpl.java:41`，TargetIssueStatServiceImpl.stat — 41-73 行按 activityId/applyNo 聚合批次表并返回计数；类注释明确收口前滞后。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R035 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：名单备注不再按 50 个 Java 字符静默截断，完整保留并参与后续 SN；上传时 C/D 单列 UTF-8 超过 50 字节或两列合计超过 targetIssue 配置（默认 100 字节）即整单拒绝。
- 代码证据：
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/util/ExcelPOIEventModel.java:294`，ExcelPOIEventModel.SheetHandler — 294-324 行原样写 businessBill；377 行起单列 50 与合计配置上限校验。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R036 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：既有定向活动 PIN 上传新增预估交易号长度拦截：按 target_award_/target_deduct_ + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是 admin 上传预检口径，与其他仓实际校验需分别记录。
- 代码证据：
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299`，ActivityFileActionApi.validationPinListEnhance — 299-324 行取 latestActivityId+1 并对 AWARD/DEDUCT 调长度校验。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:20`，TransactionCodeValidLengthUtil.invalidLength — 20 行上限 100，34 行起跳空白参数、按 String.length() 判定。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R037 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。
- 代码证据：
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:166`，ShieldActionApi.shieldBeanUseApplyParamVerification — 166 行起校验附件/原因/站点/渠道及三维度的关键字段。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:57`，ShieldApprovalLogServiceImpl.shieldBeanUseApply — 57-69 行按申请人+SHIELD_BEAN_USE_APPLY+APPLY+审批中查重。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R038 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。
- 代码证据：
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:327`，ShieldActionApi.shieldBeanReturnApplyParamVerification — 327 行起校验附件、原因及二级类目/SKU/订单类型字段。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:94`，ShieldApprovalLogServiceImpl.shieldBeanReturnApply — 94 行起按申请人+SHIELD_BEAN_RETURN_APPLY+APPLY+审批中查重。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R039 · add · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。
- 代码证据：
  - `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/business/BusinessInfoRecordActionApi.java:140`，BusinessInfoRecordActionApi 保存校验 — 140 行起三类负责人仅判对象是否为空，不再判 phone。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

#### newadmin.jpos-R001 · update · business

- 目标：`applications/newadmin.jpos/system_facts/business-rules.md`
- repo / commit：`newadmin.jpos` / `6296ee46f2e0a103f7752a3289610d7fed5902e6`
- 旧结论：既有卡仅写活动申请人更新后同步财务，未覆盖营销豆关联副池和细化部门。
- 新结论：补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。
- 代码证据：
  - `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:907`，ActivityServiceImpl.updateActivityApplicantAsync — 940-941 行遍历主/副池同步；967-979 行收集主池与 relationBeanPoolId；996 行写 ErpDept。（commit `6296ee46f2e0a103f7752a3289610d7fed5902e6`）

### newsoa.jpos（13 条）

#### newsoa.jpos-R017 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityApplicantAuditStatusUpdateImpl.java:166`，ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage — 166 行仅 APPROVED 进入，167 行首次分支，188 行重算风控关系，192 行计算到期日。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityRiskApprovalAuditStatusUpdateImpl.java:190`，ActivityRiskApprovalAuditStatusUpdateImpl.getActivityRiskApprovalManage — 190 行仅 APPROVED 进入，212 行计算到期，231-248 行按部门差集同步。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R018 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/PermissionCancelApprovalInstanceUpdateImpl.java:134`，PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus — 134/146/168 行分别处理仅注销、审批人注销、注销转移；181 行批量更新活动 erpId；217 行起仅 APPROVED 构造变更。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R019 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron，调度清单引用仍注释，不能认定自动任务已启用。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/convert/UserStatusConverter.java:26`，UserStatusConverter.fromErpStatus — 26-38 行状态映射，未知状态默认 VALID。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/impl/UserStatusTaskServiceImpl.java:22`，UserStatusTaskServiceImpl.syncUserStatus — 22-26 行依次同步申请人、审批人。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:97`，调度清单 — syncUserStatusTaskTime 引用仍处于 XML 注释。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R020 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit_status=0 CAS；非通过只更新活动审批状态。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:119`，DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus — 119-121 行通过后先更新财务，134-149 行更新规则与活动，155-160 行非通过只更新审批状态。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/exchange/ActivityMapper.xml:796`，ActivityMapper.updateActivityTime — 796-801 行活动结束时间更新带 audit_status=0。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R021 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit_status=0+status=0 CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:56`，TargetIssueAuditCallbackServiceImpl.handleAuditCallback — 56-106 行依次做 processKey、状态、主库、CAS 和活动状态更新；152-156 行驳回原因截断。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyMapper.xml:76`，TargetIssueApply.updateAuditResult — 76-85 行按 process_instance_id、audit_status=0、status=0 更新。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R022 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成 target_jpeas_task，context 写 targetType=AWARD、applyNo、issueReason 及两个备注。任务定义每分钟，但调度清单引用仍注释。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:62`，TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch — 62 行起扫描，99-136 行锁/主库/preCheck/CAS/生成任务，250-256 行写 context。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32`，调度清单 — targetIssueTaskGenerateTaskTime 引用仍注释。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R023 · add · business

- 目标：`applications/newsoa.jpos/system_facts/business-rules.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：新批次发豆执行成功或 REPEAT 后回写明细成功；明确业务失败写 FAIL+failReason 并结束任务，系统异常不落终态保留下轮重试；回写失败也保留任务，依赖 SN 防重复发豆。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:212`，JpeasTartgetAccountTaskService.awardJpeas — 212 行起识别 applyNo；227 行 REPEAT 视为成功；235 行业务失败回写；243 行成功回写；异常注释保留重试。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R024 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：失败明细重试成功通过 issue_status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:342`，JpeasTartgetAccountTaskService.writeBackIssueSuccess — 342-358 行首次回写 0 时尝试 markRetrySuccess 并刷新计数。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyDetailMapper.xml:90`，TargetIssueApplyDetail.markRetrySuccess — 90-93 行仅 issue_status=2 且 yn=1 时改成功。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R025 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueReconcileServiceImpl.java:83`，TargetIssueReconcileServiceImpl.reconcileOneBatch — 83-107 行合计不足/超出不收口，等于才 finishExecute。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:33`，调度清单 — targetIssueReconcileTaskTime 引用仍注释。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R027 · add · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：无既有规则卡；本增量前未登记该规则。
- 新结论：JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50`，ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus — 50-100 行校验流程并批量更新审批日志。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/trace/impl/ShieldApprovalLogTraceImpl.java:54`，ShieldApprovalLogTraceImpl.updateApprovalInstanceStatus — 54-94 行按流程构建并批量更新/插入轨迹日志。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R014 · update · business

- 目标：`applications/newsoa.jpos/system_facts/business-rules.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：既有卡把定向发扣幂等键统一写为“操作类型前缀+活动id+pin+业务单号”，未区分新批次申请链路。
- 新结论：保留存量 target_award_ 前缀规则，补充新批次：applyNo 非空时 SN=activityId_applyNo_pin，再按非空顺序追加 remark1/remark2，不带 target_award_ 前缀；空白后缀不拼接。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309`，JpeasTartgetAccountTaskService.buildTargetAwardSn — 309-332 行 applyNo 为空走 target_award_，否则 activityId_applyNo，再拼 pin 和非空 bill1/bill2。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R016 · update · business

- 目标：`applications/newsoa.jpos/system_facts/events.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：既有卡锚点为 JoySkyActivityStatusUpdateListener.handleMsg，仅描述活动审核状态映射。
- 新结论：原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原 FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 JoySkyUtil。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/JoySkyApprovalProcessListener.java:60`，JoySkyApprovalProcessListener.handleMsg — 60-75 行依次调用六类审批实例更新器。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/utils/JoySkyUtil.java:53`，JoySkyUtil.convertToActivityAuditStatus — 53 行起映射 CANCEL/END/ROLLBACK/FINISH。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）

#### newsoa.jpos-R015 · duplicate · business

- 目标：`applications/newsoa.jpos/system_facts/business-rules.md`
- repo / commit：`newsoa.jpos` / `03e8fcc332520563f7e4870f94e44233c4c57c82`
- 旧结论：既有卡已写发扣遇 REPEAT/0004 按成功处理。
- 新结论：核心口径不变；本次在新批次链路仍把 REPEAT 当成功，再执行新明细回写。REPEAT 本身无需改旧卡，新明细回写由新增卡承载。
- 代码证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:227`，JpeasTartgetAccountTaskService.awardJpeas — REPEAT 分支 flag=true 并记录 WARN。（commit `03e8fcc332520563f7e4870f94e44233c4c57c82`）
- 备注：重复事实，不改。

## 冲突与待补证据

以下为源码内部、跨仓或新旧事实差异；不把推断边标为 source_backed，也不以注释覆盖最终代码。

### C-001 · source_doc_vs_final_code

- 仓：fin-point-mall
- 旧/另一端：新增系分文档仍写恢复同时支持 JD_PAY_COUPON(28) 与 PAY_COUPON(14)，并描述早期按兑换单/固定节点恢复。
- 新/实际：最终代码 supports 仅 JD_PAY_COUPON(28)，恢复按 txId 查执行计划与动作记录定位节点。
- 候选处理：事实候选以最终代码为准；文档只作历史设计，不写 PAY_COUPON 已支持。
- 证据：
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51`，仅 JD_PAY_COUPON == wareType。
  - `fin-point-mall:doc/2026-09-04-Saga异常事务恢复分层策略系分.md:48`，文档写 JD_PAY_COUPON=28 与 PAY_COUPON=14。

### C-002 · comment_value_mismatch

- 仓：fin-point-mall
- 旧/另一端：getStuckDuration 注释写“默认 1h（3600 分钟）”。
- 新/实际：实际默认值为整数 3600，SQL 按 MINUTE 使用，即 3600 分钟，不是 1 小时。
- 候选处理：候选事实写 3600 分钟；是否应改默认或注释不在只读任务中处理。
- 证据：
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:704`，708 行 return 3600。
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/BusinessActivityMapper.xml:142`，INTERVAL stuckDurationMinutes MINUTE。

### C-003 · pagination_consistency_risk

- 仓：fin-point-mall
- 旧/另一端：跨库归并按 gmtCreate+id 排序，SQL ORDER BY 同样是 gmt_create,id。
- 新/实际：游标对象 lastId 实际填 bizId，SQL 同时间条件也比较 biz_id 而非 id；因此不能声称游标与排序字段完全一致。
- 候选处理：只登记现状，不将“无重无漏”写成事实；建议后续代码评审补证/修复。
- 证据：
  - `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:103`，103 行 last.getBizId() 填 lastId；85-86 行按 gmtCreate/id 排序。
  - `fin-point-mall:fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/BusinessActivityMapper.xml:150`，150-154 行比较 biz_id，但 ORDER BY id。

### C-004 · comment_vs_implementation

- 仓：newadmin.jpos
- 旧/另一端：ActivityHelper 注释称“只有审批通过+进行中”的定向发豆可用，并存在审批驳回专用文案常量。
- 新/实际：resolveTargetIssueDisableReason 实际只拒绝非进行中及 auditStatus 为空/审批中；未显式排除驳回等其他状态。
- 候选处理：候选事实只写代码实际判断，不扩写为“所有非通过状态均拒绝”；驳回表现待产品/代码复核。
- 证据：
  - `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:142`，142-164 行仅检查 ongoing 与 null/PROCESSING。

### C-005 · cross_repo_transaction_code_contract

- 仓：marketingbeans, newadmin.jpos, newsoa.jpos
- 旧/另一端：旧口径容易把 transactionCode 统一理解为 100 字节或 target_award_ 前缀规则。
- 新/实际：marketingbeans 改为 93 字符；newadmin 上传预检仍为 100 字符且模拟 target_award_/deduct_；newsoa 新批次实际 SN=activityId_applyNo_pin[_bill1][_bill2]。三者不是同一可合并阈值/格式。
- 候选处理：各仓分别记事实，不自行统一；跨仓完整资金 SN 契约与预检是否覆盖派生后缀列为待核。
- 证据：
  - `marketingbeans:marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:80`，TRANSACTION_CODE_LENGTH_MAX=93。
  - `newadmin.jpos:jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:20`，TRANSACTION_CODE_MAX_LENGTH=100。
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309`，applyNo 非空时从 activityId_applyNo 开始。

### C-006 · stale_interface_comment

- 仓：newsoa.jpos
- 旧/另一端：TargetIssueTaskGenerateService 接口注释仍写扫描 status IN (1,5) 且 status=5 不改状态。
- 新/实际：最终 ETargetIssueApplyStatus.EXECUTABLE_VALUES 仅包含 WAIT_EXECUTE=1，SQL 按该集合扫描。
- 候选处理：候选事实仅写 status=1，不保留 5 的历史口径。
- 证据：
  - `newsoa.jpos:jpos-soa-domain/src/main/java/com/jd/jpos/domain/en/ETargetIssueApplyStatus.java:25`，25-26 行集合仅 WAIT_EXECUTE。
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/TargetIssueTaskGenerateService.java:7`，注释仍写 status IN (1,5)。

### C-007 · comment_vs_implementation

- 仓：newsoa.jpos
- 旧/另一端：ETargetIssueAuditStatus 注释写“严禁改写接口活动主表 activity.audit_status”。
- 新/实际：TargetIssueAuditCallbackServiceImpl 在批次 CAS 成功后明确调用 activityDao.updateAuditStatus。
- 候选处理：以实际代码记录“成功后还更新活动主表审批状态”，并保留该内部矛盾供后续确认。
- 证据：
  - `newsoa.jpos:jpos-soa-domain/src/main/java/com/jd/jpos/domain/en/ETargetIssueAuditStatus.java:8`，注释禁止改活动主表。
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:106`，activityDao.updateAuditStatus(apply.getActivityId(), activityAuditStatus)。

### C-008 · operation_semantics_gap

- 仓：newadmin.jpos, newsoa.jpos
- 旧/另一端：admin 申请入参 operateType 允许 1=扣除/0=发放并用于审批展示。
- 新/实际：newsoa JOB-1 生成任务时 context.targetType 固定 TargetType.AWARD，未见按 operateType 分支。
- 候选处理：不得将本增量描述为扣除执行也已落地；扣除是否仅展示/是否后续实现列待核。
- 证据：
  - `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/vo/targetissue/TargetIssueSubmitVO.java:72`，注释写 1=扣除，0=发放，仅用于审批表单展示。
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:248`，ctxMap.put("targetType", TargetType.AWARD.getValue())。

### C-009 · scheduler_not_wired

- 仓：newsoa.jpos
- 旧/另一端：spring-config-job.xml 定义用户状态每日 0 点、任务生成每分钟、批次收口每 10 分钟 cron。
- 新/实际：spring-config-configuration-job.xml 中三个 ref 均为注释，不能仅凭 bean/cron 断言生产自动启用。
- 候选处理：事实候选明确“任务已定义但清单未接入”；实际线上调度配置需外部核验。
- 证据：
  - `newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32`，32-33 行 targetIssue 两个 ref 均注释；97 行用户状态 ref 注释。

### C-010 · recovery_failure_open_gap

- 仓：newsoa.jpos
- 旧/另一端：一般任务生成流程描述为 CAS 后生成并等待收口。
- 新/实际：generateTasksForBatch 在查不到活动规则时直接记录错误并 return；该返回发生在 CAS 置执行中之后，未终止或回滚批次，不能声称该异常会自动完整恢复。
- 候选处理：登记为待补证据/风险，不生成“异常自动终止”的事实。
- 证据：
  - `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:171`，171-176 行 rule==null 时 return；CAS 在 129 行已执行。

## p2-capability-inbox 新增/调整候选

以下仅为建议写入内容，未修改 `capability-map/p2-capability-inbox.yaml` 或 `capability-index.yaml`。只有源码直接证明的方向才可标 source_backed；推断关系一律不这样登记。

### add · p2-fin-point-mall-002 · 兑换 Saga 异常事务查询与恢复

- 业务说明：查询积压事务并按事务/节点/商品类型执行受限恢复，支持单笔、分库和定时扫描。
- primary / supporting：fin-point-mall / jd-sep
- domain：mall
- source_facts：applications/fin-point-mall/system_facts/business-rules.md; applications/fin-point-mall/system_facts/capabilities.md; applications/fin-point-mall/system_facts/events.md
- upstream：jd-sep 管理端（源码直连）; DongSchedule 任务分片
- downstream：Saga 主事务/执行计划/动作记录; 兑换订单状态
- confidence：source_backed
- P4 建议：ROUTE-MALL-001 增加“Saga异常恢复/积压事务/取消卡单”；能力范围仅 JD_PAY_COUPON 取消节点，不外推全商品。
- 证据锚点：fin-point-mall:fin-pointmall-app/.../ExchangeOrderRecoveryApiImpl.java:47; fin-point-mall:fin-pointmall-domain/.../JdPayCouponWareTypeRecoveryStrategy.java:51; jd-sep:jd-sep-web-man/.../ExchangeOrderRecoveryController.java:61

### update · p2-jd-sep-001 · 积分商城老架构兑换/活动商品/积分操作

- 业务说明：在既有职责上增加管理端积压 Saga 查询和单事务手动恢复代理；恢复规则仍归 fin-point-mall。
- primary / supporting：jd-sep / fin-point-mall, point-shop-sep-score, point-shop-sep
- domain：sep
- source_facts：applications/jd-sep/system_facts/capabilities.md; applications/fin-point-mall/system_facts/capabilities.md
- upstream：管理端运营/运维用户
- downstream：fin-point-mall ExchangeOrderRecoveryApi
- confidence：source_backed
- P4 建议：edge-019 可保留并补充该具体场景证据；不要把 jd-sep 写成 Saga 恢复策略实现方。
- 证据锚点：jd-sep:jd-sep-web-man/.../ExchangeOrderRecoveryController.java:61; jd-sep:jd-sep-web-man/src/main/resources/spring-config-jsf.xml:748

### add · p2-newadmin-jpos-002 · 京豆活动权限申请与注销管理

- 业务说明：覆盖活动申请人/风控审批人的申请、续期、注销、注销并转移申请及审批记录查询。
- primary / supporting：newadmin.jpos / newsoa.jpos, jifen-soa
- domain：finance
- source_facts：applications/newadmin.jpos/system_facts/business-rules.md; applications/jifen-soa/system_facts/data-model.md
- upstream：运营/业务用户
- downstream：JoySky 申请流程; 权限管理表与审批日志
- confidence：source_backed
- P4 建议：新增“权限申请/续期/注销/豆池转移申请”路由；跨仓实际生效结果加载 newsoa 对应候选。
- 证据锚点：newadmin.jpos:jpos-admin-service/.../ActivityRiskApplicantServiceImpl.java:381; newadmin.jpos:jpos-admin-service/.../ActivityRiskApprovalServiceImpl.java:387; jifen-soa:jifen-soa-rpc/.../EJoyskyPermissionType.java:5

### add · p2-newsoa-jpos-002 · 活动权限审批结果与用户状态同步

- 业务说明：消费权限 JoySky 结果，创建/续期/注销权限与关系，并同步主数据用户状态。
- primary / supporting：newsoa.jpos / newadmin.jpos, jifen-soa
- domain：jobs
- source_facts：applications/newsoa.jpos/system_facts/events.md; applications/newsoa.jpos/system_facts/business-rules.md
- upstream：JoySky 审批/轨迹 MQ; HR 主数据
- downstream：活动权限表; 活动 erpId; 审批日志
- confidence：source_backed
- P4 建议：作为 finance 权限能力的 jobs 执行侧辅能力；调度清单未接入的自动运行状态必须单列待核。
- 证据锚点：newsoa.jpos:jpos-soa-service/.../ActivityApplicantAuditStatusUpdateImpl.java:166; newsoa.jpos:jpos-soa-service/.../PermissionCancelApprovalInstanceUpdateImpl.java:134; newsoa.jpos:jpos-soa-service/.../UserStatusTaskServiceImpl.java:22

### add · p2-newadmin-jpos-003 · 豆池延期申请与审批落地

- 业务说明：发起豆池延期 JoySky 申请，通过后同步财务账户与活动/规则结束时间。
- primary / supporting：newadmin.jpos / newsoa.jpos, jifen-soa, jingbean_erp
- domain：finance
- source_facts：applications/newadmin.jpos/system_facts/business-rules.md; applications/newsoa.jpos/system_facts/events.md; applications/jifen-soa/system_facts/data-model.md
- upstream：运营申请人; JoySky 审批结果 MQ
- downstream：ERP 业务账户; 活动与活动规则
- confidence：source_backed
- P4 建议：新增“豆池延期/活动延期”路由；jingbean_erp 仅按 newsoa 对其导出服务的直接调用作证，不推其他写路径。
- 证据锚点：newadmin.jpos:jpos-admin-web/.../InterfaceActivityActionApi.java:700; newsoa.jpos:jpos-soa-service/.../DouPoolExtensionApprovalInstanceUpdateImpl.java:119; jifen-soa:jifen-soa-rpc/.../LogOperateType.java:56

### add · p2-newadmin-jpos-004 · 定向发豆批次申请与明细统计

- 业务说明：基于接口活动和名单文件创建定向发豆批次，提供审批提交、明细分页/导出及数量统计。
- primary / supporting：newadmin.jpos / newsoa.jpos
- domain：finance
- source_facts：applications/newadmin.jpos/system_facts/business-rules.md; applications/newadmin.jpos/system_facts/data-model.md; applications/newadmin.jpos/system_facts/events.md
- upstream：运营申请人; 名单 Excel/JSS
- downstream：JoySky; target_issue_apply/detail
- confidence：source_backed
- P4 建议：新增“定向发豆申请/批次明细/失败名单导出”路由；operateType=扣除的执行缺口需保留待核。
- 证据锚点：newadmin.jpos:jpos-admin-service/.../TargetIssueApplyServiceImpl.java:123; newadmin.jpos:jpos-admin-web/.../TargetIssueActionApi.java:85

### add · p2-newsoa-jpos-004 · 定向发豆审批回调、任务生成与结果收口

- 业务说明：接收定向发豆审批结果，生成发豆任务，回写明细终态并汇总批次收口。
- primary / supporting：newsoa.jpos / newadmin.jpos
- domain：jobs
- source_facts：applications/newsoa.jpos/system_facts/events.md; applications/newsoa.jpos/system_facts/business-rules.md
- upstream：JoySky 审批 MQ; target_issue_apply/detail
- downstream：既有发豆任务与京豆发放服务; 批次统计计数
- confidence：source_backed
- P4 建议：新增 jobs 执行路由；调度清单未接入不能当已自动启用；不与通用 newsoa 发扣退事实混写。
- 证据锚点：newsoa.jpos:jpos-soa-service/.../TargetIssueAuditCallbackServiceImpl.java:56; newsoa.jpos:jpos-soa-service/.../TargetIssueTaskGenerateServiceImpl.java:62; newsoa.jpos:jpos-soa-service/.../TargetIssueReconcileServiceImpl.java:83
- ID 备注：建议新 ID；p2-newsoa-jpos-002 已用于本包权限同步候选，003 可在后续分配，不强行占号。

### add · p2-newadmin-jpos-005 · 用豆/返豆屏蔽申请与审批记录

- 业务说明：按类目/商品/店铺/订单类型提交屏蔽用豆或返豆申请，维护审批中防重及审批轨迹。
- primary / supporting：newadmin.jpos / newsoa.jpos, jifen-soa
- domain：finance
- source_facts：applications/newadmin.jpos/system_facts/business-rules.md; applications/newsoa.jpos/system_facts/events.md; applications/jifen-soa/system_facts/data-model.md
- upstream：业务申请人; JoySky 审批/轨迹 MQ
- downstream：屏蔽申请日志
- confidence：source_backed
- P4 建议：仅路由“屏蔽申请/审批记录”；实际屏蔽执行器不在本增量，必须标待补，不得把下游扩写为已生效黑名单。
- 证据锚点：newadmin.jpos:jpos-admin-web/.../ShieldActionApi.java:166; newadmin.jpos:jpos-admin-service/.../ShieldApprovalLogServiceImpl.java:57; newsoa.jpos:jpos-soa-service/.../ShieldApprovalLogTraceImpl.java:54

## 收尾边界

- 本包没有修改任何项目文件，没有 pull/checkout，没有读取 legacy 生成新结论。
- 未执行测试构建；这是源码 diff 分析而非测试验收，测试文件只纳入分类统计。
- 若后续采纳 facts，需同步 README 稳定 ID 索引并运行 `bash hooks/build-card-index.sh`；本只读任务未执行写入后步骤。
- asset、asset-shop 保持 BLOCKED_source_missing。

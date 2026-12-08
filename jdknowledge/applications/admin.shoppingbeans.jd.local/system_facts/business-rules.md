# admin.shoppingbeans.jd.local business-rules

> 每条规则锚点均来自 `~/jd-repos/admin.shoppingbeans.jd.local` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [admin.shoppingbeans.jd.local-R001] `OrderGreenCalcTaskServiceImpl.calcPointsPlusScore`：Plus 会员订单返豆有专门计算逻辑(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R002] `OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore`：黔货出山订单返豆与 Plus 分开计算(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R003] `OrderAccountTaskWorkServiceImpl.saveOrderSendAccount`：订单维度发豆台账需保存，返豆需求要写订单维度追溯(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R004] `OrderGreenJpeasTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：Plus 返豆需写 ACF 台账(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R005] `RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：退款也需写 ACF 台账，逆向不是只扣回积分(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R006] `ShoppingBeansRpcServiceImpl.asyncQuerySkuBizPoints`：SKU 商业化积分信息可异步查询(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次2-购物返豆]

- [admin.shoppingbeans.jd.local-R007] `BillingServiceImpl.billing`：正向与逆向计费前均读取 `noBillingFilterCondition`，命中门店或天选订单组合时走发豆不计费过滤；配置缺失或不命中时按原计费链路继续处理。(来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R008] `OrderJpeasMqWorkServiceImpl.sendAwardMqMessage`：订单发豆完成后的计费消息发送需先过计费过滤；多倍返流水单独判断是否满足多倍返计费消息条件，避免把大盘不计费规则误套到多倍返。(来源:TRD-2025-Q2-10-施坦威计费系分+TRD-2025-Q2-16-多倍返上线,代码已验证OrderJpeasMqWorkServiceImpl.sendAwardMqMessage,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R009] `RefundAccountTaskWorkServiceImpl.sendDeductMqMessage`：退款扣豆计费消息发送前同样执行不计费过滤；多倍返逆向还会从扩展备注中识别活动类型后决定是否发计费消息。(来源:TRD-2025-Q1-14-超13月退款+TRD-2025-Q2-10-施坦威计费最终版,代码已验证RefundAccountTaskWorkServiceImpl.sendDeductMqMessage,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R010] `ManualCollectServiceImpl.getManualCollectNumber`：PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动领取降级开关保护。(来源:TRD-2025-Q2-23-PIN待领取豆系分,代码已验证ManualCollectServiceImpl.getManualCollectNumber,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R011] `ShoppingBeansManualCollectServiceImpl.getManualCollectNumber`：对外JSF封装待领取豆总数查询，需做入参校验、UMP监控和异常返回，不直接暴露底层DAO。(来源:TRD-2025-Q2-23-PIN待领取豆上线,代码已验证ShoppingBeansManualCollectServiceImpl.getManualCollectNumber,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R012] `ShoppingBeansRpcServiceImpl.queryOrderSendBeansList`：批量订单查询京豆数量和状态时先去重订单号，再并发调用订单发豆详情能力；整体由降级开关、参数校验和异常兜底保护。(来源:TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansRpcServiceImpl.queryOrderSendBeansList,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R013] `ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList`：批量订单查询必须校验PIN与订单号列表，异常入参不进入并发明细查询，避免放大下游压力。(来源:TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R014] `ShoppingBeansRpcServiceImpl.queryPredictPoints`：购物车/商详预返接口在降级时返回0豆和空明细；正常链路先算大盘返豆，再并行计算PLUS、品牌、多倍返扩展点，并异步补充SKU商业化积分信息。(来源:TRD-2025-Q2-29-商详屏蔽返豆信息+TRD-2026-H2-9-购物车预返豆批量查询接口,代码已验证ShoppingBeansRpcServiceImpl.queryPredictPoints,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R015] `RebatePredictPointsHandler.calcPoints`：京豆多倍返预返受 `rebatePredictSwitch` 控制；命中大盘商品标黑名单不计算，多倍返按当前时间查询有效活动规则并乘以购买数量。(来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-16-配置文件,代码已验证RebatePredictPointsHandler.calcPoints,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R016] `ShoppingBeansRebateServiceImpl.addRebateActivityRule`：商家端创建多倍返活动时，如果未传人群类型，默认按全部用户处理，避免老商家端请求因PLUS人群字段缺失而失败。(来源:TRD-2025-Q2-26-多倍返商家后台接口+TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateActivityRule,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R017] `ShoppingBeansRebateServiceImpl.batchAddRebateActivityBusiness`：商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记录业务日志。(来源:TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceImpl.batchAddRebateActivityBusiness,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R018] `ShoppingBeansRebateServiceImpl.batchQueryRebateSkuEffective`：多倍返活动可按SKU批量查询是否生效，用于商家/前台判断活动覆盖范围。(来源:TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceImpl.batchQueryRebateSkuEffective,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R019] `RebateActivityCacheHelper.findEffectRebateActivityRule`：多倍返实际计算依赖缓存中的有效活动规则；预返本地缓存开关打开时优先使用本地活动缓存。(来源:TRD-2025-Q2-16-配置文件,代码已验证RebateActivityCacheHelper.findEffectRebateActivityRule,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R020] `RebateActivityFileProcessWorkServiceImpl`：多倍返文件处理任务独立部署并单独分组，承担活动业务数据文件解析与落库处理。(来源:TRD-2025-Q2-16-配置文件+TRD-2025-Q2-34-plus多倍返上线,代码已验证RebateActivityFileProcessWorkServiceImpl,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R021] `RebateActivityRefreshCacheWorkServiceImpl`：多倍返缓存刷新任务按配置扫描近期变动活动，并服务于预返计算与binlake缓存同步。(来源:TRD-2025-Q2-16-配置文件,代码已验证RebateActivityRefreshCacheWorkServiceImpl,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R022] `OrderTaskWorkServiceImpl.handleTaskV2`：订单完成计算work先做订单类型、sendpay、配送和发票等公共校验；多倍返只复用公共校验，不套用大盘发票类型校验。(来源:TRD-2025-Q2-12-返豆规则+TRD-2025-Q2-16-多倍返上线,代码已验证OrderTaskWorkServiceImpl.handleTaskV2,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R023] `OrderTaskWorkServiceImpl.handleTaskV2`：计算work处理订单前需要获取动态限流令牌，避免指数交易/重试优化后因并发放大造成任务积压。(来源:TRD-2025-Q2-37-指数交易work重试优化,代码已验证OrderTaskWorkServiceImpl.handleTaskV2,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R024] `OrderGreenCalcTaskServiceImpl.calcPointsForMzsp`：青绿美妆无礼盒订单按新发放类型计算青绿积分，与Plus、黔货出山等既有计算分支分开处理。(来源:TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl.calcPointsForMzsp,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R025] `OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas`：青绿发分work按giveType区分发放场景，美妆无礼盒场景使用订单子单信息和专用memo落账。(来源:TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R026] `RefundGreenTaskWorkServiceImpl.performTask`：青绿退款扣分work需按发放台账反查应扣青绿积分，避免无发放流水或子单不匹配时误扣。(来源:TRD-2025-Q3-13-青绿返分设计,代码已验证RefundGreenTaskWorkServiceImpl.performTask,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R027] `HbaseWorkService.getOrderManualCollectExpireAccountHbase`：手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase解耦期间的新老数据兼容。(来源:TRD-2025-Q1-17-购物送豆解耦HBase+TRD-2025-Q4-青绿HBase迁移,代码已验证HbaseWorkService.getOrderManualCollectExpireAccountHbase,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R028] `CalcFilterReasonLogCleanupJob`：购物不返豆原因历史清理通过DongSchedule触发，只清理超过保留期的数据并记录执行日志。(来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压系分,代码已验证CalcFilterReasonLogCleanupJob,last_verified:2026-09-06)。
- [admin.shoppingbeans.jd.local-R029] `OcsServiceImpl.PRICE_ADJUST+checkSubTractOcsType`：POP商家调价优惠资产项236，负向扣减项，影响实付金额计算；扣减逻辑由checkSubTractOcsType配置化控制。(来源:OcsServiceImpl.java#L102+L338-398,代码已验证PRICE_ADJUST=236+checkSubTractOcsType配置方法,last_verified:2026-09-10)
- [admin.shoppingbeans.jd.local-R030] `AllowanceInfo.java+OcsServiceImpl.getAllowance`：订单补贴金信息结构（AllowanceInfo/AllowanceDetail），包含totalMoney/allowanceList/allowanceDetailList，其中allowanceDetail含type/money/skuUuidList/extInfo，用于实付金额扣减计算（如五星以旧换新补贴type=19）。(来源:AllowanceInfo.java+OcsServiceImpl.java#L444-490,代码已验证getAllowance获取逻辑,last_verified:2026-09-10)
- [admin.shoppingbeans.jd.local-R031] 购物返豆实返扣减236调价资产：计算购物返豆实返时，需将236-调价优惠（负向资产）扣减；资产拆分到商品行；PLUS侧使用大盘基础值，会有数值影响但不涉及改造。(来源:PRD-20 V1.1需求1+业务@刘钰确认,业务规则未代码确认,last_verified:2026-09-10)
- [admin.shoppingbeans.jd.local-R032] 支付完成页预返扣减236：订单支付完成页的京豆预返，实付金额需扣减236-调价优惠；订单前预返（商详/购物车/结算页）不涉及扣减；需注意OCS调价数据计算中获取不到时的降级策略。(来源:PRD-20 V1.1需求2,业务规则未代码确认,last_verified:2026-09-10)

## [退款消息来源配置-代码真相]

- [admin.shoppingbeans.jd.local-R033] `OrderTaskWorkServiceImpl.checkRefundFromSource`：退款完成消息的来源类型白名单是 DUCC 配置项（`duccWorkerConfig.getRefundFromSource()` 逗号分隔列表），非硬编码枚举；消息处理同时要求退款状态为 13（退款完成）。新增来源类型=配置加值，无代码改造(last_verified:2026-11-02)。

## [代码同步2026-11-admin.shoppingbeans.jd.local]

- [admin.shoppingbeans.jd.local-R034] `SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder`：订单前场景（购物车/商详预返、商品采销信息查询）的自营/POP判断受DUCC灰度开关控制：开启时优先解析上游透传的一级经营模式标 flbusimodel（1=自营、2=POP），解析失败再调商品中台经营模式服务查询，仍取不到兜底老号段判断；开关关闭时整体走老号段判断。灰度期间新旧判定不一致会打错误日志供对比，不影响返回结果(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R035] `SkuDataTypeCheckDomainServiceImpl.checkAfterOrder`：订单后场景（订单完成计算、退款扣豆、手动领取）的自营/POP判断与订单前同受DUCC灰度开关控制：开启时从购物车服务的SKU扩展标签解析经营模式信息判断自营/POP，取不到兜底老号段判断；新旧判定不一致打含订单号的错误日志。订单后场景依赖调用购物车接口获取SKU扩展标签，属跨服务通道依赖(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R036] `ABacklogMonitoringService.startBacklogMonitoring`：后台任务积压监控是独立DongSchedule定时任务，统一扫描约28类后台任务（订单/退款各环节work、发豆台账、黑名单、比率、多倍返文件与缓存、手动领取、发票、状态守护等）的待处理数据量；告警阈值按监控目标类名通过DUCC单独配置，阈值≤0即关闭该任务的积压监控，未配置的任务用默认阈值5；待处理量达到阈值打ERROR日志触发外部告警，未达阈值打INFO明细日志(last_verified:2026-11-02)。

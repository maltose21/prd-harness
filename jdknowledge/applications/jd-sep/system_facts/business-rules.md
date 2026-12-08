# jd-sep business-rules

> 每条规则锚点均来自 `~/jd-repos/jd-sep` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jd-sep-R001] `ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRule`：兑换订单限制新开关按规则判断，PRD 涉及限制要明确走新/老规则(last_verified:2026-11-02)。
- [jd-sep-R002] `ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRuleOld`：老限制开关仍存在，兼容需求不能只看新链路(last_verified:2026-11-02)。
- [jd-sep-R003] `SepShopExchangeServiceImpl.cancelExchange`：商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理(last_verified:2026-11-02)。
- [jd-sep-R004] `ExchangeWareHandler.checkSwitchRule`：提交兑换按业务类型和活动商品等规则分流新老链路(last_verified:2026-11-02)。
- [jd-sep-R005] `ShopHandlerUtilService.checkBusinessCancelNotRollbackStock`：部分业务组支持取消不退库存，取消需求必须写库存归还口径(last_verified:2026-11-02)。
- [jd-sep-R006] `SepShopScoreOperateServiceImpl.consumeRollBackScore`：积分消费回滚通过积分操作服务，非京豆积分不能直接按京豆回滚写(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
## [TRD-批次1-jd-sep]

- [jd-sep-R007] `ActivityWareBathAddService.bathAddActivityWare`:京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareBathAddService.bathAddActivityWare,last_verified:2026-09-06)。
- [jd-sep-R008] `ActivityWareBathAddServiceImpl.bathAddActivityWare`:活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传(来源:TRD-2026-H1-1-PRD和任务分工,代码已验证ActivityWareBathAddServiceImpl.bathAddActivityWare,last_verified:2026-09-06)。
- [jd-sep-R009] `ActivityMapper`:开启每日兑换时间段后，shop端创建活动需写入`enable_daily_exchange_time`和`daily_exchange_time_slots`(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityMapper,last_verified:2026-09-06)。
- [jd-sep-R010] `BusinessMapper`:租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验(来源:TRD-2026-H1-1-京豆商城设计,代码已验证BusinessMapper,last_verified:2026-09-06)。
- [jd-sep-R011] `CancelExchangeHandler`:sepsoa取消兑换入参新增`rollbackType`，异步任务通过`taskData`向mall透传该字段(来源:TRD-2026-H1-5-取消兑换回滚标识,代码已验证CancelExchangeHandler,last_verified:2026-09-06)。
- [jd-sep-R012] `AreaValidateServiceImpl`:ERP订单库存验资调用`AreaStockStateExport.queryAreaStockStateGlobal`判断有货状态(来源:TRD-2025-Q3-17-ERP订单校验库存,代码已验证AreaValidateServiceImpl,last_verified:2026-09-06)。
- [jd-sep-R013] `ActivityWareMapper`:活动商品表读写`promo_cost_detail`、`jingbean_cost_detail`和开关字段，提报与缓存同步不能漏字段(来源:TRD-2025-Q3-7-积分商城重构系分,代码已验证ActivityWareMapper,last_verified:2026-09-06)。
- [jd-sep-R014] `ActivityController.doBatchAddActivityWare`:老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界(来源:TRD-2025-Q2-21-plus大促库存系分,代码已验证ActivityController.doBatchAddActivityWare,last_verified:2026-09-06)。
- [jd-sep-R015] `SepShopExchangeManageServiceImpl.batchAddBlacklist`:商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述(来源:TRD-2025-Q3-18-促销驳回和支持白底图,代码已验证SepShopExchangeManageServiceImpl.batchAddBlacklist,last_verified:2026-09-06)。
- [jd-sep-R016] `DataWalletServiceImpl.rollBackScore`:老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证DataWalletServiceImpl.rollBackScore,last_verified:2026-09-06)。
- [jd-sep-R017] `JdGreenScoreServiceImpl.rollBackScore`:青绿/外部积分回滚按业务、兑换单和积分类型执行，异业迁移PRD需写明业务组与积分类型(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证JdGreenScoreServiceImpl.rollBackScore,last_verified:2026-09-06)。
- [jd-sep-R018] `ActivityWareBathAddServiceImpl.mergeWare`:活动商品新增/更新失败会记录失败日志，提报类PRD需写清失败提示和重试边界(来源:TRD-2025-Q3-18-促销驳回系分,代码已验证ActivityWareBathAddServiceImpl.mergeWare,last_verified:2026-09-06)。

## [TRD-批次5-jd-sep]

- [jd-sep-R019] `ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance`:积分兑京豆/挽单前需要按业务身份计算并校验用户可用积分，验资不足不能进入后续兑换链路(来源:TRD-2025-Q1-10-京豆-挽单验资上线方案,代码已验证ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance,last_verified:2026-09-06)。
- [jd-sep-R020] `ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore`:资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore,last_verified:2026-09-06)。
- [jd-sep-R021] `UserBehaviorServiceImpl.consumeMessage`:用户中心下线后的`se_customer`写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突(来源:TRD-2026-H2-14-se_customer,代码已验证UserBehaviorServiceImpl.consumeMessage,last_verified:2026-09-06)。
- [jd-sep-R022] `ComputeScoreExpiredUserWorker.doWorker`:首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理(来源:TRD-其他-首航过期提醒,代码已验证ComputeScoreExpiredUserWorker.doWorker,last_verified:2026-09-06)。
- [jd-sep-R023] `SendScoreExpiredNoticeSmsWorker.doBusiness`:过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明失败重试和阈值口径(来源:TRD-其他-首航过期提醒,代码已验证SendScoreExpiredNoticeSmsWorker.doBusiness,last_verified:2026-09-06)。

## [代码同步2026-11-jd-sep]

- [jd-sep-R024] `ShopHandlerUtilService.checkActivityLimitResetCycle`：活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类型必须与限购类型一致（月限配按月周期、年限配按年周期），非月/年限购不允许配重置周期(last_verified:2026-11-02)。
- [jd-sep-R025] `ActivityServiceImpl.getActivityLimitKey`：月/年限购的兑换次数按重置周期起始时刻生成周期缓存key，小月/2月末自动按当月最后一天对齐；绑定主活动限购的子活动共享父活动的限购配置（含限购类型与重置周期，从ext透传），PRD写子活动限购必须以父活动口径为准(last_verified:2026-11-02)。
- [jd-sep-R026] `LimitCacheRollBackHandler.activityLimitRollback`：取消兑换回滚限购缓存时，每人每天限购仅在兑换当日回滚，而每月/每年限购不受当日判断限制，跨月/跨年仍会回滚到对应周期key，取消回滚类PRD需按限购类型分别写回滚口径(last_verified:2026-11-02)。
- [jd-sep-R027] `ActivityWareInventoryJobBatchAddHandler.doProcess`：活动商品定时追加库存任务支持批量创建，一套规则（多商品x日期范围x每日时刻x每商品每日追加量）展开成多条任务；上限为单批100个商品、日期范围最长30个自然日、每日最多2个时刻且不可重复、起始日期不早于当天；创建前整批校验活动存在且状态正常、活动商品存在且归属正确、补充时间窗完整落在活动可兑时间内，任一不满足整批拒绝；已过点任务剔除并单条记失败，落库按分片执行、失败粒度为片，存在按uuid的重复提交拦截；本次增量：补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非法参数消耗防重标识，修正后重提不再被误判为重复。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobBatchAddHandler.java:87#ActivityWareInventoryJobBatchAddHandler.doProcess,last_verified:2026-12-08)。
- [jd-sep-R028] `ActivityWareInventoryJobBatchCancelHandler.doProcess`：定时追加库存任务支持按任务id批量撤销，仅未执行（Processing）的任务可撤、已执行（Success/Fail）保留不可撤，撤销为软删；批量撤销撤0条时不再报错而是返回撤销/跳过计数，PRD需写明返回计数口径而非报错(last_verified:2026-11-02)。
- [jd-sep-R029] `ActivityWareInventoryJobResultPageHandler.doProcess`：追加库存任务有独立执行结果分页查询接口（区别于只查未来待执行任务的任务列表接口），按商品、活动、活动商品、补充时间范围过滤，已撤销任务（yn=0）不在结果页显示，补充时间格式精确到秒；本次增量：补充执行结果页可按 Processing/Success/Fail 状态过滤，空值查全部，其他值显式报参数错误；SQL 总数与列表使用同一状态条件。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:99#ActivityWareInventoryJobResultPageHandler.checkStatus；jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:323#ActivitySupplementRecordMapper.resultPage,last_verified:2026-12-08)。
- [jd-sep-R030] `ActivityWareQueryWareForBatchHandler.doProcess`：批量选品查询活动商品单次最多100个活动商品id、一次返回全部命中结果（无分页），只返回活动状态正常的商品，活动不存在/非正常/入参未命中的id记入skipped列表返回，同时返回每项当前可追加数量（可用库存减预占库存，不足记0）(last_verified:2026-11-02)。
- [jd-sep-R031] `ActivityWareInventoryServiceImpl.doBusiness`：定时追加库存执行支持回扫窗口（配置回看分钟数0-60，0只扫当前分钟，大于0连同最近N分钟未处理任务一起捞取），执行前校验活动商品可兑换：活动id/活动商品id为空、活动不存在或已终止结束、活动商品不存在或不可兑换时任务直接置失败并跳过，不再空加库存；父子店共享父库存的活动商品（库存实时读父店）不允许定时追加(last_verified:2026-11-02)。
- [jd-sep-R032] `ExchangeController.submitExchangeOrder`：兑换提交时设备信息在原有eid基础上新增IP字段一并透传给soa，设备风控/埋点类需求涉及设备信息需同时覆盖eid与IP两个字段(last_verified:2026-11-02)。
- [jd-sep-R033] `OutSepServiceImpl.submitExchangeOrder`：兑换资格校验新增企业购用户类型，非企业购用户兑换时返回"只有企业购用户才可参与兑换"专用错误文案（与PLUS会员校验并列的独立校验项），人群资格类PRD需列全PLUS会员/人群包/企业购三类校验(last_verified:2026-11-02)。
- [jd-sep-R034] `SepConfig.isEnableUserCenter`：用户中心功能（兑换下单/取消订单时向用户中心发MQ记录用户行为）由DUCC开关统一控制，默认开启，下单、取消、回滚多处统一读同一开关，用户行为记录类需求需写明开关关闭时行为数据不记录的降级口径(last_verified:2026-11-02)。
- [jd-sep-R035] `ScoreChangeStaController.manualOperationScore`：手动发分支持指定积分有效期（有效天数1-365），过期时间为当天加有效天数；仅配置白名单内的业务类型（店铺）展示并支持该功能，白名单内未填天数时默认按180天兜底，批量发分同样按白名单默认有效期计算过期时间(last_verified:2026-11-02)。
- [jd-sep-R036] `UIComponentConfigHandler.doProcess`：shop端页面UI组件可见性由后端接口统一下发，按月/年限购组件仅plus业务组可见、手动发分指定有效期组件仅白名单业务类型可见，前端改造类PRD需先确认组件可见性开关口径而非写死展示(last_verified:2026-11-02)。
- [jd-sep-R037] `JinBeanCostDetailParser.parseJingBeanCostDetailAndSumJingBeanAmount`：京豆成本分摊明细按业务组差异化校验：京豆通业务组分摊数组为平台+事业部两方，B+业务组为平台+事业部+供应商三方且校验基准金额不得低于兑换价、分摊总额须与优惠金额一致，成本分摊PRD必须先写清业务组再定分摊方结构(last_verified:2026-11-02)。
- [jd-sep-R038] `ShopHandlerUtilService.copyBusinessProperties`：业务信息查询结果透出"促销是否允许被价格风控删除"标记，白名单业务组（默认含京豆通）的促销不允许风控删除仅积分商城可删，非白名单允许风控删除，促销管控类PRD需引用该白名单口径(last_verified:2026-11-02)。
- [jd-sep-R039] `BaseController.checkAuth`：shop端敏感操作（如删除活动商品）需通过用户业务权限校验，区分内部用户（Permission表）、商羚saas外部用户、小理erp用户三种鉴权路径，且支持DUCC降级开关临时关闭校验，权限类需求PRD需写明三类用户与降级口径(last_verified:2026-11-02)。

## [代码同步2026-12-08-jd-sep]

- [jd-sep-R040] `ActivityWareInventoryServiceImpl.retryStockJob`：定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留 Processing。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114#ActivityWareInventoryServiceImpl.retryStockJob；jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:238#ActivitySupplementRecordMapper.claimForRetry,last_verified:2026-12-08)。
- [jd-sep-R043] `JdPaasSubmitOrderServiceImpl.addStockParam`：老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:338#JdPaasSubmitOrderServiceImpl.addStockParam,last_verified:2026-12-08)。
- [jd-sep-R044] `ShopHandlerUtilService.cleanExtInfoOnRestrictionOff`：活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:530#ShopHandlerUtilService.cleanExtInfoOnRestrictionOff；jd-sep:jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:330#ActivityWare.extInfo,last_verified:2026-12-08)。
- [jd-sep-R045] `WareCommonQueryListHandler.checkParam/doProcess`：通用商品分页列表 pageSize 超过 50 直接报“分页大小不支持”；批量转换按 businessType+categoryId 做类目缓存，避免同类目重复查询。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:71#WareCommonQueryListHandler.checkParam/doProcess,last_verified:2026-12-08)。

# admin.shoppingbeans.jd.local system_facts

> P2 已从 `~/jd-repos/admin.shoppingbeans.jd.local` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `shoppingbeans`
- source_path: `~/jd-repos/admin.shoppingbeans.jd.local`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次2-购物返豆]

- TRD-batch: E购物返豆31篇、F青绿/减碳/异业返分8篇、G运维治理9篇，共48篇已过一遍；详见 `/tmp/trd-extraction-efg-report.md`。（来源:TRD-批次2-EFG清单）
- TRD-source-policy: 2026年TRD按任务书直接提取；2025年及“其他”老TRD中带类名/方法名的规则先用 `~/jd-repos/admin.shoppingbeans.jd.local` grep验证。（来源:TRD-批次2任务书）
- TRD-2026-direct: 本批直接纳入商品号段解耦、购物车预返商品标入参、购物返利worker积压SQL治理和DongSchedule worker治理事实。（来源:TRD-2026-H2-9-号段解耦+TRD-2026-H2-13-DongSchedule）
- TRD-2025-verified: 本批代码验证通过的重点锚点包括 `BillingServiceImpl`、`ShoppingBeansRpcServiceImpl`、`ShoppingBeansRebateServiceImpl`、`RebatePredictPointsHandler`、`ManualCollectServiceImpl`、`OrderTaskWorkServiceImpl`、`OrderGreenCalcTaskServiceImpl`、`CalcFilterReasonLogCleanupJob`。（来源:TRD-2025-Q2/Q3/Q4,代码已验证）
- TRD-dedupe: 多倍返以Q2配置文件、商家后台接口、PLUS多倍返需求设计和Q4提前关闭口径为准；旧版上线方案和资料页仅做索引，不重复写正文。（来源:TRD-2025-Q2-16-多倍返+TRD-2025-Q2-34-plus多倍返+TRD-2025-Q4-多倍返提前关闭）
- TRD-green-scope: 青绿减碳、青绿美妆无礼盒返分、青绿HBase迁移均归入本应用的青绿/异业返分事实，不拆到积分商城或京豆核心账本。（来源:TRD-2025-Q1-09-青绿减碳+TRD-2025-Q3-13-青绿返分+TRD-2025-Q4-青绿HBase迁移）
- TRD-ops-scope: 不返豆原因历史表、订单完成防重表、退款完成防重表、worker积压扫描和跨分片SQL治理归入本应用运维治理事实。（来源:TRD-2025-Q4-不返豆历史删除+TRD-2026-H2-13-购物返利worker积压SQL）
- TRD-old-unconfirmed: 没有代码锚点但属于流程/职责/数据模型的老TRD内容只以“业务描述未代码确认”标注，不升级为源码事实。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉+TRD-2025-Q4-青绿HBase迁移）
- TRD-not-written: 抓取错页、纯模板、纯上线操作或跨域内容未写入正文；典型包括卡中台推卡、虚拟卡JSF长文档、京东卡卡品关系等。（来源:TRD-2025-Q2-12-概要设计+TRD-2026-H1-32-评价退货扣豆重复+TRD-2025-Q4-购物返利work接入DongSchedule）
- TRD-validation: 本批新增事实分布在 README、business-rules、capabilities、responsibilities、data-model、common-risks、events 7个文件，每个文件均新增不少于8条带TRD来源的新内容。（来源:TRD-批次2验收）

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [admin.shoppingbeans.jd.local-R001] | Plus 会员订单返豆有专门计算逻辑 | business-rules.md#业务规则要点 | OrderGreenCalcTaskServiceImpl.calcPointsPlusScore | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R002] | 黔货出山订单返豆与 Plus 分开计算 | business-rules.md#业务规则要点 | OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R003] | 订单维度发豆台账需保存，返豆需求要写订单维度追溯 | business-rules.md#业务规则要点 | OrderAccountTaskWorkServiceImpl.saveOrderSendAccount | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R004] | Plus 返豆需写 ACF 台账 | business-rules.md#业务规则要点 | OrderGreenJpeasTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R005] | 退款也需写 ACF 台账，逆向不是只扣回积分 | business-rules.md#业务规则要点 | RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R006] | SKU 商业化积分信息可异步查询 | business-rules.md#业务规则要点 | ShoppingBeansRpcServiceImpl.asyncQuerySkuBizPoints | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R007] | 正向与逆向计费前均读取 noBillingFilterCondition，命中门店或天选订单组合时走发豆不计费过滤 | business-rules.md#TRD-批次2-购物返豆 | BillingServiceImpl.billing | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R008] | 订单发豆完成后的计费消息发送需先过计费过滤 | business-rules.md#TRD-批次2-购物返豆 | OrderJpeasMqWorkServiceImpl.sendAwardMqMessage | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R009] | 退款扣豆计费消息发送前同样执行不计费过滤 | business-rules.md#TRD-批次2-购物返豆 | RefundAccountTaskWorkServiceImpl.sendDeductMqMessage | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R010] | PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动领取降级开关保护 | business-rules.md#TRD-批次2-购物返豆 | ManualCollectServiceImpl.getManualCollectNumber | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R011] | 对外JSF封装待领取豆总数查询，需做入参校验、UMP监控和异常返回，不直接暴露底层DAO | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansManualCollectServiceImpl.getManualCollectNumber | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R012] | 批量订单查询京豆数量和状态时先去重订单号，再并发调用订单发豆详情能力 | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansRpcServiceImpl.queryOrderSendBeansList | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R013] | 批量订单查询必须校验PIN与订单号列表，异常入参不进入并发明细查询，避免放大下游压力 | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R014] | 购物车/商详预返接口在降级时返回0豆和空明细 | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansRpcServiceImpl.queryPredictPoints | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R015] | 京豆多倍返预返受 rebatePredictSwitch 控制 | business-rules.md#TRD-批次2-购物返豆 | RebatePredictPointsHandler.calcPoints | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R016] | 商家端创建多倍返活动时，如果未传人群类型，默认按全部用户处理，避免老商家端请求因PLUS人群字段缺失而失败 | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansRebateServiceImpl.addRebateActivityRule | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R017] | 商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记录业务日志 | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansRebateServiceImpl.batchAddRebateActivityBusiness | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R018] | 多倍返活动可按SKU批量查询是否生效，用于商家/前台判断活动覆盖范围 | business-rules.md#TRD-批次2-购物返豆 | ShoppingBeansRebateServiceImpl.batchQueryRebateSkuEffective | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R019] | 多倍返实际计算依赖缓存中的有效活动规则 | business-rules.md#TRD-批次2-购物返豆 | RebateActivityCacheHelper.findEffectRebateActivityRule | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R020] | 多倍返文件处理任务独立部署并单独分组，承担活动业务数据文件解析与落库处理 | business-rules.md#TRD-批次2-购物返豆 | RebateActivityFileProcessWorkServiceImpl | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R021] | 多倍返缓存刷新任务按配置扫描近期变动活动，并服务于预返计算与binlake缓存同步 | business-rules.md#TRD-批次2-购物返豆 | RebateActivityRefreshCacheWorkServiceImpl | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R022] | 订单完成计算work先做订单类型、sendpay、配送和发票等公共校验 | business-rules.md#TRD-批次2-购物返豆 | OrderTaskWorkServiceImpl.handleTaskV2 | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R023] | 计算work处理订单前需要获取动态限流令牌，避免指数交易/重试优化后因并发放大造成任务积压 | business-rules.md#TRD-批次2-购物返豆 | OrderTaskWorkServiceImpl.handleTaskV2 | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R024] | 青绿美妆无礼盒订单按新发放类型计算青绿积分，与Plus、黔货出山等既有计算分支分开处理 | business-rules.md#TRD-批次2-购物返豆 | OrderGreenCalcTaskServiceImpl.calcPointsForMzsp | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R025] | 青绿发分work按giveType区分发放场景，美妆无礼盒场景使用订单子单信息和专用memo落账 | business-rules.md#TRD-批次2-购物返豆 | OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R026] | 青绿退款扣分work需按发放台账反查应扣青绿积分，避免无发放流水或子单不匹配时误扣 | business-rules.md#TRD-批次2-购物返豆 | RefundGreenTaskWorkServiceImpl.performTask | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R027] | 手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase解耦期间的新老数据兼容 | business-rules.md#TRD-批次2-购物返豆 | HbaseWorkService.getOrderManualCollectExpireAccountHbase | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R028] | 购物不返豆原因历史清理通过DongSchedule触发，只清理超过保留期的数据并记录执行日志 | business-rules.md#TRD-批次2-购物返豆 | CalcFilterReasonLogCleanupJob | 2026-09-06 |
| [admin.shoppingbeans.jd.local-R029] | POP商家调价优惠资产项236，负向扣减项 | business-rules.md#TRD-批次2-购物返豆 | OcsServiceImpl.PRICE_ADJUST+checkSubTractOcsType | 2026-09-10 |
| [admin.shoppingbeans.jd.local-R030] | 订单补贴金信息AllowanceInfo/AllowanceDetail结构 | business-rules.md#TRD-批次2-购物返豆 | AllowanceInfo.java+OcsServiceImpl.getAllowance | 2026-09-10 |
| [admin.shoppingbeans.jd.local-R031] | 购物返豆实返扣减236调价资产 | business-rules.md#TRD-批次2-购物返豆 | PRD-20需求1 | 2026-09-10 |
| [admin.shoppingbeans.jd.local-R032] | 支付完成页预返扣减236，订单前预返不扣 | business-rules.md#TRD-批次2-购物返豆 | PRD-20需求2 | 2026-09-10 |
| [admin.shoppingbeans.jd.local-R033] | 退款消息来源类型白名单是DUCC配置项，新增来源=配置加值 | business-rules.md#退款消息来源配置-代码真相 | OrderTaskWorkServiceImpl.checkRefundFromSource | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R034] | 订单前场景自营/POP判断灰度：优先透传商品标，兜底商品中台查询与老号段 | business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local | SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R035] | 订单后场景自营/POP判断灰度：购物车SKU扩展标签解析，兜底老号段 | business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local | SkuDataTypeCheckDomainServiceImpl.checkAfterOrder | 2026-11-02 |
| [admin.shoppingbeans.jd.local-R036] | 任务积压监控：DUCC按任务配置告警阈值，≤0关闭，默认5，ERROR关键字告警 | business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local | ABacklogMonitoringService.startBacklogMonitoring | 2026-11-02 |
| [E001] | OrderStatus订单状态 | data-model.md#状态枚举 | OrderStatus | 2026-11-02 |
| [E002] | EMqSourceType消息来源和类型 | data-model.md#状态枚举 | EMqSourceType | 2026-11-02 |
| [E003] | EMqType消息来源和类型 | data-model.md#状态枚举 | EMqType | 2026-11-02 |
| [E004] | ESendScoreConfigType返分配置和商品类型 | data-model.md#状态枚举 | ESendScoreConfigType | 2026-11-02 |
| [E005] | EProductType返分配置和商品类型 | data-model.md#状态枚举 | EProductType | 2026-11-02 |

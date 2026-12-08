# admin.shoppingbeans.jd.local capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/admin.shoppingbeans.jd.local` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 购物返豆计算与台账

- 业务说明：按订单和业务线计算返豆，写入订单台账/ACF 台账，并支持退款台账。
- upstream：
- 购物返豆订单/退款任务
- 后台查询
- downstream：
- ACF 台账库
- 京豆/积分发放服务
- 订单消息

### C2. 商业化积分查询

- 业务说明：异步查询 SKU 商业化积分并支持订单发豆列表查询。
- upstream：
- 外部 RPC 调用方
- downstream：
- 商品/SKU 积分配置
- 手工采集服务


## 能力地图候选

- capability_name：购物返豆/商业化积分后台与任务
- primary_repo：`admin.shoppingbeans.jd.local`
- domain：`shoppingbeans`
- source_facts：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次2-购物返豆]

### C3. 多倍返活动管理与预返

- 业务说明：支持多倍返活动创建、编辑、查询、SKU生效查询、业务ID批量追加、文件处理、缓存刷新与购物车/商详预返计算。（来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceImpl/RebatePredictPointsHandler）
- upstream：京豆运营平台、商家后台、购物车/商详预返调用方。（来源:TRD-2025-Q2-16-多倍返依赖项+TRD-2025-Q2-29-商详屏蔽返豆信息,业务描述未代码确认）
- downstream：活动规则库、活动业务数据表、活动文件日志、JSS文件、审批回调MQ、binlake缓存同步、预返扩展点。（来源:TRD-2025-Q2-16-配置文件,代码已验证RebateActivityFileProcessWorkServiceImpl/RebateActivityRefreshCacheWorkServiceImpl）

### C4. PLUS人群多倍返

- 业务说明：多倍返活动支持人群类型设置，PLUS用户与全部人群/非PLUS+PLUS规则分开计算，预返结果合并进品牌/多倍返返回结构。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateActivityRule/RebatePredictPointsHandler.calcPoints）
- upstream：商家端活动配置、购物返豆后台活动配置、预返接口调用方。（来源:TRD-2025-Q2-34-plus多倍返上线,业务描述未代码确认）
- downstream：`rebate_activity_rule.population_type`、活动ext中的PLUS额外返豆值、预返返回来源类型。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证RebateActivityRuleCacheVo/RebateActivityCalcModel）

### C5. PIN待领取与订单批量查询

- 业务说明：支持按PIN查询待领取京豆总数，以及按订单号批量查询京豆数量和领取状态；批量查询复用订单发豆详情能力并进行多线程聚合。（来源:TRD-2025-Q2-23-PIN待领取豆+TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansManualCollectServiceImpl.getManualCollectNumber/ShoppingBeansRpcServiceImpl.queryOrderSendBeansList）
- upstream：首页/我的京豆等展示入口、订单列表批量展示入口。（来源:TRD-2025-Q2-23-PIN待领取豆系分+TRD-其他-我京文案展示优化,业务描述未代码确认）
- downstream：手动领取订单明细、订单发豆详情、HBase历史发豆明细、京豆交易流水查询。（来源:TRD-2025-Q2-23-PIN待领取豆系分,代码已验证ManualCollectServiceImpl.getOrderJpeasDetail）

### C6. 青绿减碳/异业返分

- 业务说明：支持青绿减碳豆池、无礼盒美妆订单识别、青绿积分计算、发放、退款扣回和ACF发豆类型落账。（来源:TRD-2025-Q1-09-青绿减碳开豆池+TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl/OrderGreenJpeasTaskWorkServiceImpl/RefundGreenTaskWorkServiceImpl）
- upstream：订单完成MQ、退款完成MQ、青绿商品/服务选择信息、豆池配置。（来源:TRD-2025-Q2-2-青绿减碳三期+TRD-2025-Q3-13-青绿返分上线,业务描述未代码确认）
- downstream：青绿发放/扣回台账、ACF台账、青绿HBase防重与明细表、积分池余额查询接口。（来源:TRD-2025-Q2-2-青绿减碳三期+TRD-2025-Q4-青绿HBase迁移,代码已验证HbaseWorkService）

### C7. 发豆计费过滤与逆向扣回

- 业务说明：支持施坦威等特殊计费场景按门店、订单类型与sendpay组合过滤发豆计费，同时保持正向发豆与退款逆向扣回逻辑一致。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing/RefundAccountTaskWorkServiceImpl.sendDeductMqMessage）
- upstream：订单完成流程、退款完成流程、计费消息发送链路。（来源:TRD-2025-Q2-10-施坦威计费系分,业务描述未代码确认）
- downstream：计费MQ、DUCC不计费过滤配置、商家退款送豆费处理口径。（来源:TRD-2025-Q1-14-超13月退款+TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing）

### C8. DongSchedule治理与历史清理

- 业务说明：购物返利worker接入DongSchedule后，覆盖订单计算、写账、退款写账、不返豆原因历史清理、消息防重历史清理和积压扫描治理。（来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证OrderTaskWorkServiceImpl/OrderAccountTaskWorkServiceImpl/RefundAccountTaskWorkServiceImpl/CalcFilterReasonLogCleanupJob）
- upstream：DongSchedule调度中心、线上积压监控、worker常驻任务参数。（来源:TRD-2026-H2-13-购物返利worker积压系分,业务描述未代码确认）
- downstream：订单完成防重表、退款完成防重表、购物不返豆原因记录表、DongLog和积压关键字监控。（来源:TRD-2025-Q4-购物不返豆原因记录表系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证DuccWorkerConfig/CalcFilterReasonLogCleanupJob）

### C9. 商品号段解耦对预返接口的承接

- 业务说明：购物车预返接口新增商品标入参，`queryPredictPoints` 与 `getPredictPointsList` 均应承接上游透传的 `flbusimodel`，且TRD要求商品中台下发后不在接口内兜底查询。（来源:TRD-2026-H2-9-购物车预返豆批量查询接口）
- upstream：购物车、结算页、商品中台透传商品标。（来源:TRD-2026-H2-9-商品号段解耦系分）
- downstream：预返计算中的自营/POP判断、商品标兼容判断、老号段判断的逐步替换。（来源:TRD-2026-H2-9-号段解耦上线+TRD-2026-H2-9-商品号段解耦系分）

### C10. 七鲜/买菜指定豆池发豆

- 业务说明：七鲜与主站买菜订单通过“查询指定订单完成时应返豆数”获取应发豆数和豆池参数，发豆worker读取订单任务中的豆池信息进行指定豆池发放。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- upstream：七鲜/买菜订单识别、指定订单返豆数查询能力。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- downstream：`order_jpeas_task` 豆池参数、发豆worker、发豆监控和异常记录；七鲜/买菜订单不写入 `order_jpeas_mq`。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）

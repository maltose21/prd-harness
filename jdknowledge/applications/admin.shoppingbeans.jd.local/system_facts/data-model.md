# admin.shoppingbeans.jd.local data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- JingBeanRequestDTO：京豆请求。
- ManualCollectOrderTask/ManualCollectOrderDetail/SkuDetail：手工采集订单任务与明细。
- RebateActivityRule/RebateActivityFileLog：返利活动规则和文件日志。

## 状态/枚举

- [E001]OrderStatus：订单状态 (last_verified:2026-11-02)。
- [E002]EMqSourceType/[E003]EMqType：消息来源和类型 (last_verified:2026-11-02)。
- [E004]ESendScoreConfigType/[E005]EProductType：返分配置和商品类型 (last_verified:2026-11-02)。

## [TRD-批次2-购物返豆]

- `order_jpeas_task`：七鲜/买菜下沉要求在订单发豆任务中保存指定豆池参数JSON，发豆worker读取后按指定豆池发放；默认值为空。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- `order_jpeas_mq`：七鲜和买菜订单不写发积分消息任务，因为此类订单不执行后续发积分消息worker。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- `noBillingFilterCondition`：DUCC结构包含 `venderIds` 与 `orderType_sendPay` 等过滤集合，用于门店和天选订单发豆不计费判断。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证DuccJingBeanConfig.setNoBillingFilterCondition/BillingServiceImpl.billing）
- `rebate_activity_business`：多倍返活动业务数据表保存 `activity_id`、`business_id`、活动类型、业务归属和扩展信息，用于活动命中范围判断。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证RebateActivityBusinessCacheVo）
- `rebate_activity_rule`：多倍返活动规则表保存 `activity_id`、`rebate_type`、`threshold`、返利内容、活动类型、活动状态和扩展字段。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证RebateActivityRuleCacheVo）
- `rebate_type`：多倍返返豆规则类型包括倍率 `magnification`、固定数量 `amount`、金额比例 `ratio`，比例类型还受ERP白名单控制。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证DuccJingBeanConfig.getRebateRatioPinWhiteList）
- `rebate_activity_rule.population_type`：PLUS多倍返新增参与人群属性，枚举语义为全部用户 `all`、PLUS用户 `plus`、非PLUS+PLUS `plus_noPlus`。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateActivityRule）
- `plusRebateValue`：PLUS多倍返在活动ext属性中保存PLUS额外返豆值，预返计算需随活动规则进入多倍返模型。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证RebateActivityCalcModel）
- `rebate_activity_file_log`：多倍返活动文件日志表记录活动文件处理过程，供文件处理work消费和追踪。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证RebateActivityFileLog）
- `rebatePredictSwitch`：多倍返预返计算总开关，0关闭、1开启；关闭时多倍返扩展点不返回结果。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证DuccJingBeanConfig.getRebatePredictSwitch/RebatePredictPointsHandler.calcPoints）
- `rebateActivityLocalCacheSwitch`：多倍返预返本地缓存开关，开启后活动规则可使用本地缓存提升预返读取效率。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证DuccJingBeanConfig.getRebateActivityLocalCacheSwitch/RebateActivityCacheHelper）
- `rebatePredictPointsResultTimeout`：多倍返预返结果超时配置默认按商详50ms口径控制，避免预返链路拖慢页面。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证DuccJingBeanConfig.getRebatePredictPointsResultTimeout）
- `manualCollectTotalSWitch`：PIN待领取京豆总数接口的DUCC降级开关，老机器不依赖该新配置，新服务无配置时不应报错。（来源:TRD-2025-Q2-23-PIN待领取豆上线,代码已验证DuccJingBeanConfig/ManualCollectServiceImpl.getManualCollectNumber）
- `getOrderJpeasDetailQueryHbase`：订单发豆详情查询是否优先读取HBase的开关，支撑手动领取、批量订单查询和HBase迁移兼容。（来源:TRD-2025-Q1-17-购物送豆解耦HBase+TRD-2025-Q2-30-批量订单查京豆,代码已验证DuccJingBeanConfig.getGetOrderJpeasDetailQueryHbase/ManualCollectServiceImpl.getOrderJpeasDetail）
- `manualCollectExpireAccountWriteOldTable`/`manualCollectExpireAccountWriteNewTable`/`manualCollectExpireAccountReadOldTable`/`manualCollectExpireAccountReadNewTable`：手动领取过期台账迁移期间以开关控制新旧表读写。（来源:TRD-2025-Q1-17-购物送豆解耦HBase,代码已验证DuccJingBeanConfig）
- `greenMzspFilterSwitch`：青绿美妆无礼盒商品过滤开关，默认开启，用于控制美妆青绿积分识别。（来源:TRD-2025-Q3-13-青绿返分上线,代码已验证DuccGreenConfig.getGreenMzspFilterSwitch）
- `EGreenGiveType`/`ESendBeanType.GREEN_MZSP`：青绿美妆无礼盒场景新增发放类型和ACF送豆类型，其中ACF类型标识为青绿-美妆商品。（来源:TRD-2025-Q3-13-青绿返分设计,代码已验证EGreenGiveType/ESendBeanType）
- `PredictRequest.predictSkuRequestList.extMap.flbusimodel`：商品号段解耦后，购物车预返入参透传商品标；1代表自营，2代表POP，TRD要求由商品中台下发且不在本接口兜底查。（来源:TRD-2026-H2-9-购物车预返豆批量查询接口）
- `workMqRepeatHistoryDelBeforeDay`：消息防重历史清理默认保留365天，超过保留期的数据由DongSchedule清理任务删除。（来源:TRD-2025-Q4-不返豆历史删除系分,代码已验证DuccWorkerConfig.getWorkMqRepeatHistoryDelBeforeDay）
- `CalcFilterReasonLog`：购物不返豆原因历史清理按表序、结束ID、原因编号和时间条件删除1年前数据，用于缓解历史表磁盘告警。（来源:TRD-2025-Q4-购物不返豆原因记录表系分,代码已验证CalcFilterReasonLogCleanupJob/CalcFilterReasonLogServiceImpl.deleteHistoryData）
- `rateLimiterListenerKey`/`workRetryTimesConfig`：指数交易与work重试优化通过限流和重试配置控制订单完成MQ、计算work的吞吐与重试节奏。（来源:TRD-2025-Q2-37-指数交易配置文件,代码已验证DynamicRateLimiter/ERateLimiterKey）

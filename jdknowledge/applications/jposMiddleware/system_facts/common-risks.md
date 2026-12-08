# jposMiddleware common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ActivityRuleRpcServiceImpl.checkExpireSettingType`：特殊过期配置格式错误会被拦截。
- `JingBeanCommonRpcService.reverseBeansQueryForOrderId`：逆向查询依赖订单、pin、SKU，缺一会影响结果。
- `DeductionRuleManager.queryRuleExpressionByPoinsType`：积分类型拼写/传值错误会查错规则。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次4-jposMiddleware]

- TRD-2025-Q2-32风险：PC流水若仍依赖总条数count，会放大高频查询压力并抵消NoCount改造收益。
- TRD-2025-Q3-12风险：隐藏流水若实现为物理删除，会破坏对账和审计；只能作为展示/查询过滤口径。
- TRD-2025-Q3-余额汇总风险：文档只有接口标识和入参示例，未给出出参字段，PRD不得臆造余额汇总结构。
- TRD-2025-其他-PC前后端分离风险：签名字段由门面补齐，前端若自行拼签名会造成鉴权失败或安全风险。
- TRD-2026-H1-6风险：继续调用WQ skey/token老接口超过治理周期会触发邮件/工单升级并带来用户体验风险。

## [TRD-批次6-jposMiddleware]

- TRD-2026-其他京喜迁移DUCC灰度步骤要求先观察接口监控和日志，再切换开关以DUCC为准；若默认值、getter/setter或生产分组配置遗漏，会导致配置源切换后行为不一致(来源:TRD-2026-其他-京喜迁移ducc)。
- TRD-2025-Q2-25客服工作台HTTPS治理要求确认“直接升HTTPS是否有兼容风险、是否同时支持HTTP和HTTPS”；中间层改造需保留兼容窗口和回滚入口(来源:TRD-2025-Q2-25-客服工作台https,业务描述未代码确认)。
- TRD-2025-Q3-1 app英文版若语言标未透传或查询端未按语言标取文案，会出现英文端仍展示中文流水；门面层需把语言标作为展示口径的一部分验收(来源:TRD-2025-Q3-1-app英文版设计,业务描述未代码确认)。

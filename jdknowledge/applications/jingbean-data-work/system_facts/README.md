# jingbean-data-work system_facts

> P2 已从 `~/jd-repos/jingbean-data-work` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `jobs`
- source_path: `~/jd-repos/jingbean-data-work`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次5-jingbean-data-work]

- TRD-批次5覆盖domain统计、大数据Spark3.4升级、KSA交易流水和用户中心下线影响，来源为R域5篇。
- TRD-2025-Q2-13要求“复用domain字段、domain落库并推送大数据表”，本应用负责统计加工和回跑。
- TRD-2025-Q3-19要求Q3前完成Spark3.4相关任务升级，统计任务迁移需保留口径和问题排查记录。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jingbean-data-work-R001] | 收支消息先过过滤校验，未通过会被丢弃 | business-rules.md#业务规则要点 | IncomeExpendMqListener.checkFilterIncomeExpendMq | 2026-11-02 |
| [jingbean-data-work-R002] | 按消息流水统计用户收支，统计口径依赖流水消息 | business-rules.md#业务规则要点 | IncomeExpendMqListener.handleMessageCommon | 2026-11-02 |
| [jingbean-data-work-R003] | 消费消息会构造系统消息实体，字段缺失会影响统计 | business-rules.md#业务规则要点 | IncomeExpendMqListener.buildJingbeanSysmessEntity | 2026-11-02 |
| [jingbean-data-work-R004] | 用户月统计通过 DRC/MQ 消息触发 | business-rules.md#业务规则要点 | UserMontStatDrcMqMessageListener.onMessage | 2026-11-02 |
| [jingbean-data-work-R005] | 月度收支支持回跑处理 | business-rules.md#业务规则要点 | ReRunIncomeExpendMonthServiceImpl.handle | 2026-11-02 |
| [jingbean-data-work-R006] | 用户统计可通过 RPC 保存或更新，重复上报应更新而非新增 | business-rules.md#业务规则要点 | UserStatisticsRpcImpl.saveOrUpdateUserStatistics | 2026-11-02 |
| [jingbean-data-work-R007] | 统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增 | business-rules.md#TRD-批次5-jingbean-data-work | UserStatisticsRpcImpl.saveOrUpdateUserStatistics | 2026-09-06 |
| [jingbean-data-work-R008] | 收支统计依赖交易流水消息处理，KSA等跨站点消息需保留site、tenantId和pointsType后再汇总 | business-rules.md#TRD-批次5-jingbean-data-work | IncomeExpendMqListener.handleMessageCommon | 2026-09-06 |
| [jingbean-data-work-R009] | 月度收支支持回跑，Spark3.4升级或口径修正后需能按请求重算月统计 | business-rules.md#TRD-批次5-jingbean-data-work | ReRunIncomeExpendMonthServiceImpl.handle | 2026-09-06 |
| [jingbean-data-work-R010] | 收支统计消费入口按MQ批量消息触发，domain字段扩展必须兼容批量反序列化和异常重投 | business-rules.md#TRD-批次5-jingbean-data-work | IncomeExpendMqListener.onMessage | 2026-09-06 |
| [jingbean-data-work-R011] | 统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水 | business-rules.md#TRD-批次5-jingbean-data-work | IncomeExpendMqListener.checkFilterIncomeExpendMq | 2026-09-06 |
| [E001] | IncomeExpendHandlerMessageTypeEn收支消息类型 | data-model.md#状态枚举 | IncomeExpendHandlerMessageTypeEn | 2026-11-02 |
| [E002] | MarketingBeansResultEn营销豆处理结果 | data-model.md#状态枚举 | MarketingBeansResultEn | 2026-11-02 |
| [E003] | JimdbKeyEn缓存和监控 key | data-model.md#状态枚举 | JimdbKeyEn | 2026-11-02 |
| [E004] | UmpKeyEn缓存和监控 key | data-model.md#状态枚举 | UmpKeyEn | 2026-11-02 |

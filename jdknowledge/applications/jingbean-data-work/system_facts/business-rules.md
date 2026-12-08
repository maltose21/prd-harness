# jingbean-data-work business-rules

> 每条规则锚点均来自 `~/jd-repos/jingbean-data-work` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jingbean-data-work-R001] `IncomeExpendMqListener.checkFilterIncomeExpendMq`：收支消息先过过滤校验，未通过会被丢弃(last_verified:2026-11-02)。
- [jingbean-data-work-R002] `IncomeExpendMqListener.handleMessageCommon`：按消息流水统计用户收支，统计口径依赖流水消息(last_verified:2026-11-02)。
- [jingbean-data-work-R003] `IncomeExpendMqListener.buildJingbeanSysmessEntity`：消费消息会构造系统消息实体，字段缺失会影响统计(last_verified:2026-11-02)。
- [jingbean-data-work-R004] `UserMontStatDrcMqMessageListener.onMessage`：用户月统计通过 DRC/MQ 消息触发(last_verified:2026-11-02)。
- [jingbean-data-work-R005] `ReRunIncomeExpendMonthServiceImpl.handle`：月度收支支持回跑处理(last_verified:2026-11-02)。
- [jingbean-data-work-R006] `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`：用户统计可通过 RPC 保存或更新，重复上报应更新而非新增(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次5-jingbean-data-work]

- [jingbean-data-work-R007] `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`:统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证UserStatisticsRpcImpl.saveOrUpdateUserStatistics,last_verified:2026-09-06)。
- [jingbean-data-work-R008] `IncomeExpendMqListener.handleMessageCommon`:收支统计依赖交易流水消息处理，KSA等跨站点消息需保留site、tenantId和pointsType后再汇总(来源:TRD-其他-KSA,代码已验证IncomeExpendMqListener.handleMessageCommon,last_verified:2026-09-06)。
- [jingbean-data-work-R009] `ReRunIncomeExpendMonthServiceImpl.handle`:月度收支支持回跑，Spark3.4升级或口径修正后需能按请求重算月统计(来源:TRD-2025-Q3-19-大数据升级,代码已验证ReRunIncomeExpendMonthServiceImpl.handle,last_verified:2026-09-06)。
- [jingbean-data-work-R010] `IncomeExpendMqListener.onMessage`:收支统计消费入口按MQ批量消息触发，domain字段扩展必须兼容批量反序列化和异常重投(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证IncomeExpendMqListener.onMessage,last_verified:2026-09-06)。
- [jingbean-data-work-R011] `IncomeExpendMqListener.checkFilterIncomeExpendMq`:统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水(来源:TRD-2025-Q3-19-大数据升级,代码已验证IncomeExpendMqListener.checkFilterIncomeExpendMq,last_verified:2026-09-06)。

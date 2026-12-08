# 独立源码核验报告

日期：2026-10-27。独立只读核验已实际执行；主会话复读关键发放公式和配置保存代码后采纳以下结论。

## 已验证事实

| 结论 | 证据 |
|---|---|
| 指定接口已有营销豆有效期天数返回 | ~/jd-repos/jifen-soa/jifen-soa-service/src/main/java/com/jd/jpos/service/jingbean/impl/JingBeanExtensionServiceImpl.java:381-394 |
| 查询值来自活动规则的 marketingEffectiveDays | 同上；jifen-soa-dao/src/main/resources/sqlmap/exchange/ActivityRuleMapper.xml:50-58 |
| 发放按记录创建日期增加配置天数后，取该日23:59:59 | ~/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:557-568；marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/DateUtil.java:51-60 |
| 日期基准优先采用请求createDate，未传才用当前时间 | ~/jd-repos/marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/AbstractService.java:501-503 |
| 活动起止日期与到账京豆到期日不同 | JingBeanExtensionServiceImpl.java:396-401 |

## 扩展配置不能当已生效规则

ERP 的 expireUnit、expireRule、expireSettingCode 有字段、枚举、保存代码与SQL映射。创建能够保存这些配置，可由配置查询读取，但在本轮限定的 jifen-soa / jingbean_erp / marketingbeans 源码范围内未找到它们参与营销豆发放计算的实现。

- 配置保存：~/jd-repos/jingbean_erp/jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:271-281。
- 单位枚举：ExpireUnitEn.java:12-16，包含天、周、月、季度、年。
- 自定义设置枚举：ExpireSettingTypeEn.java:11-13，唯一设置为使用发放入参中的自定义。
- 发放读取：marketingbeans-dao/src/main/resources/mapper/BusinessAccountsMapper.xml:15-17、28-30，只读 is_marketing 和 marketing_effective_days 等原有字段，不包含三项扩展配置。

因此，本期不凭枚举推断固定日期、周期结束、按周/月或发放入参自定义规则已经生效，也不将其纳入确定验收项。限定范围内未命中不等于证明线上或其他仓库不存在实现。

## 现成能力与最小建议

- 复用指定接口的营销豆有效期天数，不新增相同作用字段或另建接口。
- 普通豆允许无有效期返回，历史发豆明细不在范围内。
- 不用活动结束日期替代京豆到期日；不把配置天数说成从查询时刻起算或连续N×24小时。
- 本轮事实能支撑“营销豆按天有效期规则查询”，不能支撑新增有效期模式。

## 执行边界

本报告是本地源码核验，不是生产联调。未改产品代码、知识事实或规则配置；独立核验未运行LLM生成脚本。两个前置定位代理曾调用失败，不计作核验或审查完成。

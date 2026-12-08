# jingbean-data-work data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- JingbeanSysmessEntity：京豆系统消息统计实体。
- UserStatisticsRequestDTO/UserStatisticsResponseDTO：用户统计请求响应。
- UserStatisticsEntity：用户统计持久对象。

## 状态/枚举

- [E001]IncomeExpendHandlerMessageTypeEn：收支消息类型 (last_verified:2026-11-02)。
- [E002]MarketingBeansResultEn：营销豆处理结果 (last_verified:2026-11-02)。
- [E003]JimdbKeyEn/[E004]UmpKeyEn：缓存和监控 key (last_verified:2026-11-02)。

## [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13统计数据模型需包含domain字段，且domain需要落库并推送到大数据表。
- TRD-其他-KSA交易流水样例包含topBusinessID、secondBusinessID、orgId、site、pointsType、accountNo和tenantId等归因字段。
- TRD-2025-Q3-19 Spark3.4升级任务清单以任务id、任务名称、任务负责人管理升级范围。

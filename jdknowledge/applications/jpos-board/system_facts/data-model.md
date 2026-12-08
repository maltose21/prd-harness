# jpos-board data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- UserBeansDetail：用户持豆明细。
- BoardActivityDayStatRequest/ActivityAlarmLogRequest：活动统计和告警查询。
- ResultDTO/FinanceDetailDTO：看板响应对象。

## 状态/枚举

- [E001]ActivityStatusTypeEnum/[E002]ActivityStatStatusType：活动统计状态 (last_verified:2026-11-02)。
- [E003]ReportStatusType：报表状态 (last_verified:2026-11-02)。
- [E004]DataAuthType：数据权限类型 (last_verified:2026-11-02)。

## [TRD-批次5-jpos-board]

- TRD-2025-Q2-13看板指标应包含domain、投放点位、触点领取、核销使用和费用范围。
- TRD-2026-H1-11`stat_activity_detail_d`查询涉及business_type、yn、event_date、activity_id等字段，索引设计应覆盖筛选条件。
- TRD-2025-Q3-19 Spark3.4任务清单以任务id和任务名称标识待升级作业，展示侧需保留任务归属。

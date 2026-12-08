# jpos.work data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- BusinessTask/Task：业务任务和 MQ 任务。
- TransactionDetail：任务关联流水。
- AlarmTypeEnum/EActivityWarnStatus：预警类型和状态。

## 状态/枚举

- [E001]ActivityAlarmLogReason：活动告警原因 (last_verified:2026-11-02)。
- [E002]AlarmTypeEnum：告警类型 (last_verified:2026-11-02)。
- [E003]EActivityWarnStatus：活动预警状态 (last_verified:2026-11-02)。

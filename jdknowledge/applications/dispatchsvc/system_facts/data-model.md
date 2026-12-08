# dispatchsvc data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- DataCompareTask/UserAccountsCompareTask：数据比对任务。
- ActivityRuleStatusTask/WarningActivityTask：活动状态和预警任务。
- UserAccount：迁移账户对象。

## 状态/枚举

- [E001]TaskExceptionCode/[E002]ExceptionCode：任务异常码 (last_verified:2026-11-02)。
- [E003]ActivityStatus：活动状态 (last_verified:2026-11-02)。
- [E004]BeanOperateTypeEnum：豆操作类型 (last_verified:2026-11-02)。
- [E005]ReturnStateEnum：返回状态 (last_verified:2026-11-02)。

# point-shop-sep-score data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- ScoreChange/ScoreChangeQuery：积分变化与查询条件。
- ScoreUnifiedOperateResult：统一操作结果。
- ScoreDetailOfDayPeriodStatVO/PlanScoreChangeStaVO：统计视图。

## 状态/枚举

- [E001]RiskUserApproveStatusEnum/[E002]RiskUserWhiteStatusEnum：风险用户审批和白名单状态 (last_verified:2026-11-02)。
- [E003]ApproveStatusEnum：审批状态 (last_verified:2026-11-02)。
- [E004]CheckRuleTypeEnum：风控规则检查类型 (last_verified:2026-11-02)。

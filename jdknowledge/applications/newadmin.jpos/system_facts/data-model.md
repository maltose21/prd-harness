# newadmin.jpos data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- Activity/ActivityRule/ActivityRulesItems：活动、规则和规则项。
- PushConfigDTO/PushStrategyConfigDTO：过期触达配置。
- ActivityThresholdWarning：活动阈值预警。

## 状态/枚举

- [E001]ActivityType：活动类型 (last_verified:2026-11-03)。
- [E002]RiskLevelEnums：风险等级 (last_verified:2026-11-03)。
- [E003]PermissionUpdateEnums：权限变更状态 (last_verified:2026-11-03)。
- [E004]PushConfigIllegalEnums：推送配置非法原因 (last_verified:2026-11-03)。

## [TRD-批次4-newadmin.jpos]

- TRD-2025-Q1-06数据事实：activity_cost_belong新增fourth_dept_id字段，四级成本需求会影响下游bdm/fdm调度表消费。
- TRD-2025-Q2-27数据事实：重复pin聚合维度是pin、businessBill1、businessBill2，聚合后豆数需进入活动规则明细上下文。
- TRD-2025-Q2-27数据事实：activity_rules_items在同一arid、itype、strings维度只保留一条规则项，重复发放量不应拆成重复行。
- TRD-2026-H1-21数据事实：MKT子任务响应包含taskId、feeCategoryFirst、feeCategorySecond、feeCategoryThird四类展示字段。
- TRD-2026-H1-10数据事实：pointsBusinessConfigMaps配置承载pointsType、tenantId、callerId、businessId、key、name等用户积分查询下拉数据。

## [代码同步2026-12-08-newadmin.jpos]

- [newadmin.jpos-R031] `ETargetIssueApplyStatus`：定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3 已完成/4 已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责申请与名单写入，执行状态和发放结果由 newsoa.jpos 回写。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueApplyStatus.java:27#ETargetIssueApplyStatus；newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueDetailStatus.java:17#ETargetIssueDetailStatus,last_verified:2026-12-08)。

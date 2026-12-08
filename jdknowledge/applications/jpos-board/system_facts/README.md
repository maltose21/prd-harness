# jpos-board system_facts

> P2 已从 `~/jd-repos/jpos-board` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `board`
- source_path: `~/jd-repos/jpos-board`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次5-jpos-board]

- TRD-批次5覆盖domain统计、Spark3.4升级、慢SQL索引治理和实时/离线看板边界，来源为R/T两域。
- TRD-2025-Q2-13要求看板展示能按domain呈现费用效率，不能只保留活动或业务ID总量。
- TRD-2026-H1-11慢SQL清单明确多张活动/统计表需补索引，看板查询应复用分页、时间范围和复合索引条件。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jpos-board-R001] | 活动收支趋势默认提供近 7 天统计 | business-rules.md#业务规则要点 | ActivityIncomeExpendStatController.query7Days | 2026-11-02 |
| [jpos-board-R002] | 活动收支明细分页查询，页面不能一次拉全量 | business-rules.md#业务规则要点 | ActivityIncomeExpendStatController.queryByPage | 2026-11-02 |
| [jpos-board-R003] | 活动状态有总数查询，状态卡片与明细列表可分开取数 | business-rules.md#业务规则要点 | ActivityStatusController.querySum | 2026-11-02 |
| [jpos-board-R004] | 余额不足豆池报警记录有独立查询入口 | business-rules.md#业务规则要点 | ActivityMonitorController.activityCanUseDayList | 2026-11-02 |
| [jpos-board-R005] | 京豆业务统计支持分页 | business-rules.md#业务规则要点 | JingBeanBusinessController.queryByPage | 2026-11-02 |
| [jpos-board-R006] | 实时数据有专门接口，不能用离线日报冒充实时 | business-rules.md#业务规则要点 | RealTimeDataController.queryRealTime | 2026-11-02 |
| [jpos-board-R007] | 活动收支统计明细必须分页查询，domain维度接入后不能一次性拉全量数据 | business-rules.md#TRD-批次5-jpos-board | ActivityIncomeExpendStatController.queryByPage | 2026-09-06 |
| [jpos-board-R008] | 活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势 | business-rules.md#TRD-批次5-jpos-board | ActivityIncomeExpendStatController.query7Days | 2026-09-06 |
| [jpos-board-R009] | 实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询 | business-rules.md#TRD-批次5-jpos-board | RealTimeDataController.queryRealTime | 2026-09-06 |
| [jpos-board-R010] | 京豆业务统计列表按日期倒序分页，domain维度加入后仍需走分页查询避免大范围慢查 | business-rules.md#TRD-批次5-jpos-board | JingBeanBusinessController.queryByPage | 2026-09-06 |
| [jpos-board-R011] | 统计汇总按pin、activityId或statType分支求和，PRD要说明domain维度是否进入汇总条件 | business-rules.md#TRD-批次5-jpos-board | JingBeanBusinessController.querySum | 2026-09-06 |
| [E001] | ActivityStatusTypeEnum活动统计状态 | data-model.md#状态枚举 | ActivityStatusTypeEnum | 2026-11-02 |
| [E002] | ActivityStatStatusType活动统计状态 | data-model.md#状态枚举 | ActivityStatStatusType | 2026-11-02 |
| [E003] | ReportStatusType报表状态 | data-model.md#状态枚举 | ReportStatusType | 2026-11-02 |
| [E004] | DataAuthType数据权限类型 | data-model.md#状态枚举 | DataAuthType | 2026-11-02 |

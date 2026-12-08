# pop-bean common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo`：活动风控字段缺失会影响商家京豆消费校验。
- `BeanTaskJob.delExpireBeanDetailDB`：明细逻辑删除会影响历史报表和客诉追溯。
- `BeanRecoverTaskJob.refreshPlanDaily`：重刷任务可能覆盖统计口径，需限定日期和计划范围。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc风险：dbconfig与DUCC字段数不一致会造成线上配置读错，灰度前必须逐字段check。
- TRD-2025-其他-pop大表治理风险：ES/DB统计口径切换若未同步运营报表，会出现同一计划发豆数不一致。
- TRD-2025-其他-pop大表治理风险：历史流水清理需分ES和DB观察，任一失败都不能用另一端成功替代验收。
- TRD-2025-其他-pop监控治理风险：MQ失败后若商户余额回滚也失败，会形成资损风险，需保留告警和人工处置入口。
- TRD-2026-H2-14风险：用户中心老接口下线如果只做管理端改造，核心发豆/风控依赖仍可能在运行期失败。

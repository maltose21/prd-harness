# dispatchsvc common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `YiTengMoveConsumeBeansMessageListener.onMessage`：伊藤有独立迁移链路，库存/兑换相关需求需额外验证。
- `SQLUtils.genSqlUpdate`：动态 SQL 更新范围配置错误会放大数据修复风险。
- `DBTableMapperConfig.buildTransDetailBySendDetail`：字段映射错误会造成迁移后流水不可对账。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

# dispatchsvc system_facts

> P2 已从 `~/jd-repos/dispatchsvc` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `sep`
- source_path: `~/jd-repos/dispatchsvc`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [dispatchsvc-R001] | 活动规则状态按单任务处理，批量调度要拆任务 | business-rules.md#业务规则要点 | ActivityRuleStatusTask.handle | 2026-11-02 |
| [dispatchsvc-R002] | 预警活动任务按单任务处理，失败需可重试 | business-rules.md#业务规则要点 | WarningActivityTask.handle | 2026-11-02 |
| [dispatchsvc-R003] | 营销豆冻结原交易码可批量修复为空，PRD 要说明修复范围 | business-rules.md#业务规则要点 | UpdateFreezeOriginTransCodeTask.updateFrozenOriginTransCode | 2026-11-02 |
| [dispatchsvc-R004] | 兑鸥消费豆迁移通过 MQ 消费 | business-rules.md#业务规则要点 | DuiOuMoveConsumeBeansMessageListener.onMessage | 2026-11-02 |
| [dispatchsvc-R005] | 伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查 | business-rules.md#业务规则要点 | YiTengMoveConsumeBeansMessageListener.onMessage | 2026-11-02 |
| [dispatchsvc-R006] | 迁移会由发放明细构造操作流水，字段映射不能缺 | business-rules.md#业务规则要点 | DBTableMapperConfig.buildTransDetailBySendDetail | 2026-11-02 |
| [E001] | TaskExceptionCode任务异常码 | data-model.md#状态枚举 | TaskExceptionCode | 2026-11-02 |
| [E002] | ExceptionCode任务异常码 | data-model.md#状态枚举 | ExceptionCode | 2026-11-02 |
| [E003] | ActivityStatus活动状态 | data-model.md#状态枚举 | ActivityStatus | 2026-11-02 |
| [E004] | BeanOperateTypeEnum豆操作类型 | data-model.md#状态枚举 | BeanOperateTypeEnum | 2026-11-02 |
| [E005] | ReturnStateEnum返回状态 | data-model.md#状态枚举 | ReturnStateEnum | 2026-11-02 |

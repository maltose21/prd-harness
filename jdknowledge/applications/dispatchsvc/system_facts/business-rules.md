# dispatchsvc business-rules

> 每条规则锚点均来自 `~/jd-repos/dispatchsvc` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [dispatchsvc-R001] `ActivityRuleStatusTask.handle`：活动规则状态按单任务处理，批量调度要拆任务(last_verified:2026-11-02)。
- [dispatchsvc-R002] `WarningActivityTask.handle`：预警活动任务按单任务处理，失败需可重试(last_verified:2026-11-02)。
- [dispatchsvc-R003] `UpdateFreezeOriginTransCodeTask.updateFrozenOriginTransCode`：营销豆冻结原交易码可批量修复为空，PRD 要说明修复范围(last_verified:2026-11-02)。
- [dispatchsvc-R004] `DuiOuMoveConsumeBeansMessageListener.onMessage`：兑鸥消费豆迁移通过 MQ 消费(last_verified:2026-11-02)。
- [dispatchsvc-R005] `YiTengMoveConsumeBeansMessageListener.onMessage`：伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查(last_verified:2026-11-02)。
- [dispatchsvc-R006] `DBTableMapperConfig.buildTransDetailBySendDetail`：迁移会由发放明细构造操作流水，字段映射不能缺(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

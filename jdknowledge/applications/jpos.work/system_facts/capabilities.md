# jpos.work capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jpos.work` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 活动到期和余额预警调度

- 业务说明：定时扫描活动到期、豆池余额风险并向关注人发送咚咚/邮件。
- upstream：
- 定时调度
- downstream：
- 活动配置/关注人
- 咚咚/邮件
- 任务表

### C2. MQ/BusinessTask 调度补偿

- 业务说明：锁定、执行并更新任务成功失败状态。
- upstream：
- JPOS 定时任务
- downstream：
- MQ 任务表
- 业务任务表


## 能力地图候选

- capability_name：JPOS 活动到期、预警与 MQ 任务调度
- primary_repo：`jpos.work`
- domain：`jobs`
- source_facts：`applications/jpos.work/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

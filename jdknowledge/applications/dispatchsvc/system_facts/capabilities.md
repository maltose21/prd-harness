# dispatchsvc capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/dispatchsvc` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 积分/京豆迁移调度与消息消费

- 业务说明：消费多业务线迁移 MQ，处理收入/消费豆迁移、活动状态任务和冻结字段修复。
- upstream：
- 迁移 MQ/定时任务
- downstream：
- 营销豆/京豆流水表
- 活动规则任务
- 动态 SQL/数据比对


## 能力地图候选

- capability_name：数据迁移、活动状态和冻结字段调度
- primary_repo：`dispatchsvc`
- domain：`sep`
- source_facts：`applications/dispatchsvc/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

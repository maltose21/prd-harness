# jingbean.dataBack.worker capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jingbean.dataBack.worker` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆数据回刷补偿任务

- 业务说明：对失败/锁定/同步异常的京豆数据任务进行查询、解锁、重置和重跑。
- upstream：
- 运维/定时调度
- downstream：
- 任务表
- MQ 发送链路
- 交易明细库


## 能力地图候选

- capability_name：京豆数据回刷与失败任务补偿
- primary_repo：`jingbean.dataBack.worker`
- domain：`jobs`
- source_facts：`applications/jingbean.dataBack.worker/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

# jingbean-data-work capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jingbean-data-work` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆收支统计消费

- 业务说明：消费京豆流水消息，过滤后更新用户收支和月度统计。
- upstream：
- 京豆系统消息/MQ
- downstream：
- 用户统计表
- 统计 RPC
- 监控


## 能力地图候选

- capability_name：京豆收支统计与用户月统计消费
- primary_repo：`jingbean-data-work`
- domain：`jobs`
- source_facts：`applications/jingbean-data-work/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13支持按domain归因统计业务费用，覆盖优惠券、京豆、红包、直降和现金类成本。
- TRD-2025-Q3-19 Spark3.4升级覆盖一批财经大数据任务，升级不应改变原统计口径。
- TRD-其他-KSA支持沙特站点交易流水和过期消息字段进入统一统计链路。

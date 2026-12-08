# jingbean-binlake capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jingbean-binlake` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆余额变更同步

- 业务说明：消费余额/过期/交易变更消息，更新普通豆与营销豆缓存。
- upstream：
- Binlake/JMQ 数据变更
- downstream：
- Redis/JimDB 缓存
- 营销豆/普通豆账户数据

### C2. 交易回滚消息处理

- 业务说明：消费京豆交易回滚消息并做幂等、成功/失败状态识别。
- upstream：
- 交易回滚消息生产方
- downstream：
- 用户可见流水/交易请求转换


## 能力地图候选

- capability_name：京豆 Binlake 变更消费与缓存/回滚同步
- primary_repo：`jingbean-binlake`
- domain：`finance`
- source_facts：`applications/jingbean-binlake/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次5-jingbean-binlake]

- TRD-2025-Q3-21 jingbean-binlake具备过期任务去重写入能力，避免同一pin同一年过期任务重复生成。
- TRD-2025-Q2-7 PLUS过期通知依赖binlake订阅大数据新表，将近30天过期营销豆结果转成MQ。
- TRD-其他-010日志留痕要求失败发豆/扣豆调用可被独立采集，便于后续logbook平台消费。

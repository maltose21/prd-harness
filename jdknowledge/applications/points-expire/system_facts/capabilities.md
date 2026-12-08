# points-expire capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/points-expire` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 普通豆过期扣减任务

- 业务说明：批量计算用户过期普通豆、调用余额/消费能力扣减，并维护年度过期记录。
- upstream：
- 年度过期调度
- 过期查询调用方
- downstream：
- jingbean-core 余额/消费
- 短信/通知
- 用户年度余额表

### C2. 过期扣减失败重试与对账

- 业务说明：对扣减失败用户做重试，并通过余额比对发现差异。
- upstream：
- 运维/调度
- downstream：
- 对账任务
- 监控/消息记录


## 能力地图候选

- capability_name：普通豆过期扣减与过期查询通知
- primary_repo：`points-expire`
- domain：`jobs`
- source_facts：`applications/points-expire/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次5-points-expire]

- TRD-2025-Q1-02酒行过期要求支持按租户、站点、积分类型和年份批量圈定过期用户并进入扣减链路。
- TRD-2025-Q2-7 PLUS过期通知要求支持未来30天过期营销豆人群识别，优先通过大数据出数而不是登录实时全量查询。
- TRD-2026-H1-16过期推送优化要求按京豆标签、过期数量和推送策略选择APP、短信或AI外呼，并兼容旧推送任务。

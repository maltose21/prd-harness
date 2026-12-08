# newsoa.jpos capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/newsoa.jpos` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 老 SOA 京豆发扣退服务

- 业务说明：兼容老业务的京豆发放、扣除、强扣、回滚和过期查询。
- upstream：
- 老 JPOS/RPC 调用方
- downstream：
- jifen-soa
- marketingbeans
- points-expire
- MQ 任务表


## 能力地图候选

- capability_name：JPOS SOA 发扣退与过期查询任务
- primary_repo：`newsoa.jpos`
- domain：`jobs`
- source_facts：`applications/newsoa.jpos/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-03能力：运营后台依赖的类目接口需切换到新版本，旧类目接口下线前必须确认调用方影响。
- TRD-2025-Q1-06能力：豆池创建支持成本四级维度，并要求新代码/老数据、老代码/新数据兼容。
- TRD-2025-Q2-27能力：DMS定向上传可承接单文件重复用户，后端负责把重复明细转为可执行的发扣豆任务结构。
- TRD-2025-Q4能力：类目缓存同步由订阅任务驱动，newsoa侧PRD需标明与实际缓存执行仓的边界关系。
- TRD-2026-H1-17能力：科技主体配置化后，运营可通过DUCC变更主体，研发变更应聚焦配置校验与可观测性。

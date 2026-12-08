# jpos-board capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jpos-board` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆看板统计查询

- 业务说明：为看板前端提供活动、用户、业务、实时和告警统计的分页/合计/趋势查询。
- upstream：
- jpos-board-frontend 页面
- downstream：
- 统计库
- jingbean-data-work 统计数据
- 用户/活动服务


## 能力地图候选

- capability_name：京豆数据看板后端统计查询
- primary_repo：`jpos-board`
- domain：`board`
- source_facts：`applications/jpos-board/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次5-jpos-board]

- TRD-2025-Q2-13 jpos-board需要支持按domain查看各系统发资产费用、投放点位、领取和核销效率。
- TRD-2026-H1-11看板侧涉及`stat_activity_detail_d`查询，需使用business_type、yn、activity_id或event_date组合索引降低全表扫描。
- TRD-2025-Q3-19 Spark3.4升级后，看板读取的离线统计结果需与升级前任务口径一致。

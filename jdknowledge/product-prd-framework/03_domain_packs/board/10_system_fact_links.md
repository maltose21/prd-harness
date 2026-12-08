# 10 系统事实链接

| 能力 | 主仓 | 辅仓 | system_facts 路径 | 状态 |
|---|---|---|---|---|
| 京豆数据看板后端统计查询 | `jpos-board` | `jpos-board-frontend`、`jingbean-data-work`、`jifen-soa` | `applications/jpos-board/system_facts/responsibilities.md`；`applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/capabilities.md`；`applications/jpos-board/system_facts/common-risks.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 京豆数据看板前端页面展示与导出 | `jpos-board-frontend` | `jpos-board` | `applications/jpos-board-frontend/system_facts/responsibilities.md`；`applications/jpos-board-frontend/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/capabilities.md`；`applications/jpos-board-frontend/system_facts/common-risks.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 活动收支、活动状态和余额不足告警记录展示 | `jpos-board` | `jpos-board-frontend` | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/events.md` | P2 已重提，适合 board 需求入口 |
| 页面筛选、表格下载和图表渲染 | `jpos-board-frontend` | `jpos-board` | `applications/jpos-board-frontend/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/data-model.md`；`applications/jpos-board-frontend/system_facts/events.md` | P2 已重提，写 PRD 时需同步后端查询口径 |
| 活动/用户/业务统计的数据来源追溯 | `jpos-board` | `jingbean-data-work`、用户/活动服务 | `applications/jpos-board/system_facts/capabilities.md`；`capability-map/capability-index.yaml` | P2 已重提；跨仓具体调用方在能力图中仍需按消费方复核 |

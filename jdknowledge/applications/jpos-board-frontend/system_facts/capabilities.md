# jpos-board-frontend capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jpos-board-frontend` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆看板页面展示与导出

- 业务说明：展示京豆用户、活动、业务和历史统计，并通过后端接口查询/下载。
- upstream：
- 看板运营/分析用户
- downstream：
- jpos-board HTTP 接口
- 浏览器图表和表格组件


## 能力地图候选

- capability_name：京豆数据看板前端页面
- primary_repo：`jpos-board-frontend`
- domain：`board`
- source_facts：`applications/jpos-board-frontend/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

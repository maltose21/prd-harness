# jpos-board-frontend responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/jpos-board-frontend`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 提供京豆看板 HTML/JS 页面，包括用户京豆明细、用户持豆、用户收支、活动收支、历史数据和首页图表。
- 通过 serviceDomain 调用 jpos-board 后端分页、导出和趋势接口。
- 提供时间筛选、事业部/业务分类筛选、表格下载和图表渲染。

## 不做什么

- 不计算后端统计口径。
- 不直接调用账本扣减或发放能力。
- 不承接运营后台配置。

## 职责边界判断

- 若需求需要“京豆数据看板前端页面”，优先纳入 `jpos-board-frontend` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `jpos-board-frontend`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

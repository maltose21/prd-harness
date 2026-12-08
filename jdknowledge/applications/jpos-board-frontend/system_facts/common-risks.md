# jpos-board-frontend common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `userJingBean.queryTableV3`：前端拼接查询参数，新增筛选项要同步 search-field。
- `selectNew.loadSelectOptions`：筛选项加载失败会影响全部页面条件选择。
- `userIncomeExpend.initConsumeNumTable`：收入/消费两套表格容易错用下载地址。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

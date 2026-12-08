# jpos-board-frontend business-rules

> 每条规则锚点均来自 `~/jd-repos/jpos-board-frontend` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jpos-board-frontend-R001] `userJingBean.initTableV3`：用户京豆明细页初始化表格时配置查询和下载地址(last_verified:2026-11-02)。
- [jpos-board-frontend-R002] `userJingBean.queryTableV3`：表格查询通过后端分页接口拉取数据，前端不自行聚合(last_verified:2026-11-02)。
- [jpos-board-frontend-R003] `userIncomeExpend.initIncomeTable`：用户收入表使用用户收支统计分页接口(last_verified:2026-11-02)。
- [jpos-board-frontend-R004] `userIncomeExpend.initConsumeNumTable`：用户消费表与收入表分开初始化，消费指标不能复用收入列(last_verified:2026-11-02)。
- [jpos-board-frontend-R005] `selectNew.loadSelectOptions`：部门和业务分类筛选项从后端 URL 加载(last_verified:2026-11-02)。
- [jpos-board-frontend-R006] `main.initNav`：页面导航初始化决定看板入口结构(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

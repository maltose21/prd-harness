# jpos-board-frontend system_facts

> P2 已从 `~/jd-repos/jpos-board-frontend` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `board`
- source_path: `~/jd-repos/jpos-board-frontend`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jpos-board-frontend-R001] | 用户京豆明细页初始化表格时配置查询和下载地址 | business-rules.md#业务规则要点 | userJingBean.initTableV3 | 2026-11-02 |
| [jpos-board-frontend-R002] | 表格查询通过后端分页接口拉取数据，前端不自行聚合 | business-rules.md#业务规则要点 | userJingBean.queryTableV3 | 2026-11-02 |
| [jpos-board-frontend-R003] | 用户收入表使用用户收支统计分页接口 | business-rules.md#业务规则要点 | userIncomeExpend.initIncomeTable | 2026-11-02 |
| [jpos-board-frontend-R004] | 用户消费表与收入表分开初始化，消费指标不能复用收入列 | business-rules.md#业务规则要点 | userIncomeExpend.initConsumeNumTable | 2026-11-02 |
| [jpos-board-frontend-R005] | 部门和业务分类筛选项从后端 URL 加载 | business-rules.md#业务规则要点 | selectNew.loadSelectOptions | 2026-11-02 |
| [jpos-board-frontend-R006] | 页面导航初始化决定看板入口结构 | business-rules.md#业务规则要点 | main.initNav | 2026-11-02 |
| [E001] | 前端没有独立业务状态枚举；状态来自 jpos-board 后端返回 | data-model.md#状态枚举 | [无代码锚点,状态枚举] | 2026-11-02 |

# 01 范围与边界

## 本域管什么

- 京豆数据看板后端统计查询，包括活动收支、活动状态、实时数据、用户活跃、用户持豆、业务统计、分页明细、近 7 天趋势、合计数据和余额不足告警记录；来源：`applications/jpos-board/system_facts/responsibilities.md`、`applications/jpos-board/system_facts/business-rules.md`。
- 京豆看板前端页面，包括用户京豆明细、用户持豆、用户收支、活动收支、历史数据、首页图表、时间筛选、事业部/业务分类筛选、表格下载和图表渲染；来源：`applications/jpos-board-frontend/system_facts/responsibilities.md`、`applications/jpos-board-frontend/system_facts/business-rules.md`。
- 看板页面到后端查询/下载接口的展示链路，前端通过后端分页、导出和趋势能力取数，不在前端自行聚合指标；来源：`applications/jpos-board-frontend/system_facts/capabilities.md`、`applications/jpos-board-frontend/system_facts/business-rules.md`。
- 统计展示类 PRD 的指标口径、数据源、刷新时效、筛选条件、下载范围、权限可见性和异常提示；来源：`applications/jpos-board/system_facts/common-risks.md`、`applications/jpos-board-frontend/system_facts/common-risks.md`。

## 本域不管什么

- 不生成原始京豆流水，不承接发豆扣豆交易，不直接维护活动规则；来源：`applications/jpos-board/system_facts/responsibilities.md`。
- 不计算后端统计口径、不直接调用账本扣减或发放能力、不承接运营后台配置；来源：`applications/jpos-board-frontend/system_facts/responsibilities.md`。
- 不处理购物返豆、积分商城兑换订单、豆池预算审批、京豆账本余额或资产落账；来源：`applications/jpos-board/system_facts/responsibilities.md`、`applications/jpos-board-frontend/system_facts/responsibilities.md`。
- 不把告警邮件收件人、活动创建信息或豆池上限配置写成看板能力；这类需求只在看板展示告警记录时进入 board，创建/通知/预算侧需按上游域继续路由；来源：`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`、`applications/jpos-board/system_facts/business-rules.md`。

## 上下游边界

- 看板运营/分析用户在前端页面选择时间、事业部、业务分类等筛选项，前端调用 `jpos-board` 后端查询/下载能力，后端从统计库、统计数据和用户/活动服务取数后返回页面；来源：`applications/jpos-board-frontend/system_facts/capabilities.md`、`applications/jpos-board/system_facts/capabilities.md`。
- 后端看板没有业务 MQ，主要通过 HTTP 查询返回看板结果；新增 PRD 不能承诺“消息实时推送到看板”，应写清查询刷新或页面重新加载；来源：`applications/jpos-board/system_facts/events.md`、`applications/jpos-board-frontend/system_facts/events.md`。
- 涉及活动收支趋势、活动状态卡片、余额不足告警和实时数据时，页面展示与明细查询可以分开取数，PRD 要分别定义卡片、趋势、列表和下载；来源：`applications/jpos-board/system_facts/business-rules.md`、`applications/jpos-board-frontend/system_facts/business-rules.md`。

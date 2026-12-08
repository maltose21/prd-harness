# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 京豆数据看板 | 面向运营/分析用户展示京豆活动、用户、业务、实时和历史统计的页面与后端查询能力。 | `applications/jpos-board/system_facts/capabilities.md`；`applications/jpos-board-frontend/system_facts/capabilities.md` | 只展示和查询，不生成原始流水、不执行发扣豆。 |
| 活动收支趋势 | 活动收支按时间维度展示的趋势数据，现有后端支持近 7 天趋势查询。 | `applications/jpos-board/system_facts/business-rules.md` | 不能和分页明细混成一个口径，图表和列表要分开写。 |
| 活动状态统计 | 看板活动状态的总数/卡片统计能力。 | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/data-model.md` | 状态卡片与明细列表可分开取数，需定义状态口径。 |
| 余额不足豆池报警记录 | 看板可查询的活动豆池余额不足告警记录。 | `applications/jpos-board/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` | 记录查询属于 board；告警邮件发送人和豆池上限配置需路由到上游能力。 |
| 实时数据 | 看板后端提供的实时查询能力。 | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/common-risks.md` | 实时指标依赖实时数据源，不能承诺与离线报表完全一致。 |
| 数据权限类型 | 看板实时数据存在可见范围控制。 | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/common-risks.md` | 新增指标需写清哪些角色/范围可见。 |
| 页面筛选项 | 页面用于限定查询范围的条件，如活动、时间、事业部、业务分类。 | `applications/jpos-board-frontend/system_facts/data-model.md`；`applications/jpos-board-frontend/system_facts/business-rules.md` | 新增筛选要同步前端查询参数和后端取数口径。 |
| 表格下载 | 前端基于看板后端能力导出当前统计或明细数据。 | `applications/jpos-board-frontend/system_facts/responsibilities.md`；`applications/jpos-board-frontend/system_facts/business-rules.md` | 下载字段、筛选范围和页面列表字段不能默认相同，需在 PRD 明确。 |
| 用户持豆明细 | 看板展示用户持豆相关明细的业务对象。 | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board-frontend/system_facts/responsibilities.md` | 属于展示查询，不代表账本权威余额。 |

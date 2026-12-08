# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 树 1：统计/告警需求是否属于 board | 需求是在“展示/查询告警记录或统计指标”，还是在“配置上限、收件人或发邮件”？ | 展示/查询记录 → 进入 board；配置上限/收件人/邮件 → 路由上游活动/任务能力。 | board PRD 只写查询、筛选、列表、图表和下载；不写活动创建规则或邮件发送逻辑。 | `applications/jpos-board/system_facts/responsibilities.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 树 1：走通样本 #08 | #08 要求每日发豆上限预警邮件收件人增加研发/产品负责人，同时存在余额不足/到期等告警场景。 | 告警邮件发送人 → 非 board 主职责；告警记录查询 → board 可展示。 | 输出中拆出“通知规则不归 board”“告警记录展示归 board”，避免把创建/邮件写进看板。 | `docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`；`applications/jpos-board/system_facts/business-rules.md` |
| 树 2：新增统计指标如何落地 | 指标是实时、近 7 天趋势、分页明细、合计还是历史报表？ | 实时 → 写刷新和权限；趋势 → 写时间粒度；明细 → 写分页/排序；合计 → 写汇总口径；历史 → 写查询范围。 | PRD 必须分别定义图表、卡片、列表和下载，不能用一个“统计值”覆盖。 | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/common-risks.md` |
| 树 2：走通样本 #04 | #04 提到平台维度、活动维度、用户维度的京豆数据统计和看板。 | 维度新增 → 先确认指标来源和页面入口；再确认是否影响已有趋势/明细/下载。 | 输出指标维度表、页面入口、筛选项、下载字段和验收口径。 | `docs/training/raw-prds/04-京豆能力向上收口.md`；`applications/jpos-board-frontend/system_facts/responsibilities.md` |
| 树 3：筛选/下载改造是否完整 | 需求只改页面筛选，还是要同步后端查询和下载？ | 只改页面 → 不完整；页面+后端查询+下载字段一致 → 可进入 PRD。 | 增加筛选项取值来源、默认值、查询参数、列表字段、下载字段、失败提示。 | `applications/jpos-board-frontend/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/common-risks.md` |
| 树 3：权限和可见范围 | 新指标或页面是否涉及数据权限类型？ | 涉及 → 写角色/范围/不可见提示；不涉及 → 写“沿用当前看板权限”。 | 避免把实时数据或敏感统计默认展示给所有用户。 | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/common-risks.md` |

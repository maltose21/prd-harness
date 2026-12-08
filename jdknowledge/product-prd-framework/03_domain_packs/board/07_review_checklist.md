# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 域边界 | Blocker | PRD 没有把发豆扣豆、原始流水、活动规则维护、邮件发送人维护写成 board 职责。 | `applications/jpos-board/system_facts/responsibilities.md`；`applications/jpos-board-frontend/system_facts/responsibilities.md` |
| 指标口径 | Blocker | 每个指标都有数据源、时间粒度、刷新方式、页面展示位置、空态和验收口径。 | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/common-risks.md` |
| 趋势/明细/合计分离 | Major | 近 7 天趋势、分页明细和合计不混用；图表、列表和卡片分别说明。 | `applications/jpos-board/system_facts/business-rules.md` |
| 筛选与下载 | Major | 新增筛选项同步查询、列表、下载字段、默认值、失败提示和无数据处理。 | `applications/jpos-board-frontend/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/common-risks.md` |
| 权限可见性 | Major | 实时指标和敏感统计写清可见角色、可见范围和无权限提示。 | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/common-risks.md` |
| 异常状态 | Major | 查询失败、筛选加载失败、下载失败、无数据、权限不足均有页面处理。 | `applications/jpos-board-frontend/system_facts/common-risks.md`；`applications/jpos-board-frontend/system_facts/events.md` |
| 训练样例对照 | Major | 统计看板类对照 #04；告警/预警类对照 #08，确认是否属于展示查询或应转上游域。 | `docs/training/raw-prds/04-京豆能力向上收口.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |

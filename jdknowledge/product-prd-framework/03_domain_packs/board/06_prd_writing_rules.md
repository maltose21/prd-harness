# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| 写统计指标必须同时写指标定义、数据源、时间粒度、刷新方式和展示位置。 | board 的实时、近 7 天趋势、分页明细和合计是不同取数形态，混写会导致验收口径不一致。 | “新增活动效果看板，实时展示近 7 天活动收支明细。” | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/common-risks.md` |
| 写页面筛选必须同步写查询参数、默认值、空态和下载范围。 | 前端筛选项从后端加载，筛选失败会影响全部页面条件选择，下载地址也容易错用。 | “增加事业部筛选，列表和导出按筛选结果展示。” | `applications/jpos-board-frontend/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/common-risks.md` |
| 写告警需求先拆“记录展示”和“告警规则/通知发送”。 | board 只有告警记录查询；告警邮件收件人、活动创建字段和豆池上限配置不是看板职责。 | “看板新增每日发豆上限配置，并给研发、产品发预警邮件。” | `applications/jpos-board/system_facts/responsibilities.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 写实时看板必须说明与离线统计可能不一致的解释口径。 | 实时指标依赖实时数据源，不能承诺与离线报表完全一致。 | “实时数据与日报数据保持完全一致。” | `applications/jpos-board/system_facts/common-risks.md` |
| 写权限必须写可见角色、范围和无权限提示。 | 看板存在数据权限类型，新增指标不写权限会造成数据越权展示。 | “新增业务统计入口，所有用户登录后可见。” | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/common-risks.md` |

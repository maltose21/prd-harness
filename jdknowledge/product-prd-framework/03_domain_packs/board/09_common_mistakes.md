# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 把近 7 天趋势、分页明细和合计写成同一个“活动收支统计”。 | 图表、列表和卡片验收口径不一致，后端取数也可能不是同一入口。 | PRD 只有一个统计字段，没有区分趋势、明细、合计。 | 拆成趋势图、明细列表、合计卡片三类输出。 | `applications/jpos-board/system_facts/business-rules.md`；`applications/jpos-board/system_facts/common-risks.md` |
| 把实时数据写成与离线日报完全一致。 | 实时源和离线报表短期不一致时会被误判为故障。 | PRD 出现“实时数据与日报一致”“实时等同最终口径”。 | 写清实时源、刷新频率、延迟说明和离线对齐口径。 | `applications/jpos-board/system_facts/common-risks.md` |
| 只改前端筛选，不写后端查询和下载同步。 | 页面能筛选但导出错、列表错或筛选项加载失败无法兜底。 | PRD 只有“新增筛选项”，没有下载字段和失败状态。 | 增加取值来源、默认值、查询参数、下载范围和失败提示。 | `applications/jpos-board-frontend/system_facts/business-rules.md`；`applications/jpos-board-frontend/system_facts/common-risks.md` |
| 把收入表和消费表下载地址/字段复用。 | 用户收支数据错列或导出错误，影响运营分析。 | PRD 写“收支表格导出同列表”，没有收入/消费分表字段。 | 收入表、消费表分别定义字段、下载入口和验收样例。 | `applications/jpos-board-frontend/system_facts/common-risks.md` |
| 把告警邮件规则写进看板域。 | 看板开发无法承担活动创建、邮件发送和收件人规则，需求落错系统。 | PRD 出现“在看板配置每日发豆上限/发送邮件给负责人”。 | board 只写告警记录查询；规则和邮件路由上游活动/任务域。 | `applications/jpos-board/system_facts/responsibilities.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 新指标不写数据权限。 | 敏感统计被越权展示，或不同用户看到的数据口径无法解释。 | PRD 没有角色、事业部、业务线或权限不足提示。 | 增加可见范围、权限判断、无权限提示和验收账号。 | `applications/jpos-board/system_facts/data-model.md`；`applications/jpos-board/system_facts/common-risks.md` |

# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| 写过期扣减必须写“查询余额 → 扣减 → 年度记录 → 重试 → 对账”。 | 普通豆过期是批量消费动作，不是展示字段。 | “到期后自动清零”但不写扣减请求、失败重试和余额对账。 | `applications/points-expire/system_facts/business-rules.md`；`applications/points-expire/system_facts/common-risks.md` |
| 写任务补偿必须限定任务范围，不能写“一键全部重跑”。 | 解锁或重置范围过大会重复处理或覆盖正常数据。 | “失败任务支持重试”但不写任务号、日期、用户、批次或状态。 | `applications/jingbean.dataBack.worker/system_facts/common-risks.md` |
| 写活动/豆池预警必须写触发窗口、活动状态、开关和收件人。 | 现有提醒按活动状态、时间窗口和配置决定，不是所有活动都提醒。 | “豆池不足邮件通知相关人”但不写进行中、7 天、开关、申请人/关注人/产品/研发。 | `applications/jpos.work/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 写统计或导出必须写数据源、过滤规则、时间范围和上限。 | 收支统计来自消息过滤，导出过大或只导当前页都会造成漏数/误解。 | “导出全部数据”但不写筛选条件、条数上限和失败文件处理。 | `applications/jingbean-data-work/system_facts/business-rules.md`；`docs/training/raw-prds/16-京豆优化需求.md` |
| 写过期回滚必须按原批次，不得按用户余额反推。 | 年度/月度快照是过期计算依据，反推会导致错退。 | “给用户补回过期京豆”但不写原扣减批次和历史快照。 | `applications/jbeanAccount/system_facts/business-rules.md`；`applications/jbeanAccount/system_facts/common-risks.md` |
| 写老 SOA 兼容任务必须保留过滤原因和过期查询口径。 | 任务执行前会按规则过滤，过期查询还区分普通豆和营销豆。 | “老链路正常执行”但不写被过滤任务如何展示。 | `applications/newsoa.jpos/system_facts/business-rules.md`；`applications/newsoa.jpos/system_facts/common-risks.md` |

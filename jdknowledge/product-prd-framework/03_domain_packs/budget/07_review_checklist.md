# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 域归属 | Blocker | 需求落在预算账户、豆池、调用方、财务同步；用户发扣豆转 finance，提醒调度转 jobs，兑换订单转 mall。 | `applications/jingbean_erp/system_facts/responsibilities.md`；`applications/jifen-soa/system_facts/responsibilities.md`；`applications/jpos.work/system_facts/responsibilities.md`；`applications/fin-point-mall/system_facts/responsibilities.md` |
| 调用方完整性 | Blocker | 有调用方主档、业务关系、接口权限状态、生效和停用口径。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/data-model.md` |
| 豆池扣减参数 | Blocker | 业务、金额、类型齐全，有校验失败提示和对账口径。 | `applications/jingbean_erp/system_facts/common-risks.md` |
| 余额比对 | Major | 写明异步消息、比对结果、差异处理、处理时效和失败兜底。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/events.md` |
| 活动资料分工 | Major | 预算/财务资料与运营规则配置分章节或分系统描述。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/newadmin.jpos/system_facts/business-rules.md` |
| 预警联动 | Major | 豆池不足/到期/每日上限预警写清触发值、调度链路、收件人和通知模板。 | `docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`；`applications/jpos.work/system_facts/business-rules.md` |
| 训练样例对照 | Major | 接入对照 #18，活动创建对照 #05/#08，预警对照 #08。 | `docs/training/raw-prds/18-风控线索确认发京豆.md`；`docs/training/raw-prds/05-活动创建申请流程全线上化.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |

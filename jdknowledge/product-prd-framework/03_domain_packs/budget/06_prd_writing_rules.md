# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| 新系统接入必须写“调用方 + 调用方业务关系”两步。 | 只建调用方不建业务关系会导致授权不可用。 | “给风控开通发豆接口”但不写绑定哪个业务。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md`；`docs/training/raw-prds/18-风控线索确认发京豆.md` |
| 豆池扣减或缓存变更必须写业务、金额、类型。 | 参数不完整会失败，也无法对账。 | “扣减豆池余额”但没有业务线、金额、扣减类型。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/common-risks.md` |
| 豆池余额比对必须写异步，不得承诺即时一致。 | 比对通过消息触发，存在处理延迟。 | “提交后豆池余额实时校准”但没有比对状态。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/events.md` |
| 活动创建必须区分预算/财务资料和运营规则配置。 | 同名“活动”在预算侧和运营后台职责不同。 | “新增活动字段”但不说明字段落在预算资料还是活动规则。 | `applications/jingbean_erp/system_facts/business-rules.md`；`applications/newadmin.jpos/system_facts/business-rules.md`；`docs/training/raw-prds/05-活动创建申请流程全线上化.md` |
| 预算展示必须写账户、分配明细和刷新时效。 | 只看豆池余额会看不到分配和差异来源。 | “展示预算余额”但无业务账户、分配明细、比对状态。 | `applications/jingbean_erp/system_facts/data-model.md`；`applications/jingbean_erp/system_facts/capabilities.md` |
| 豆池预警需求必须把调度和收件人交给 jobs 链路确认。 | budget 管余额和比对，预警发送由任务调度承接。 | “豆池不足发邮件”但不写调度、开关、收件人。 | `applications/jingbean_erp/system_facts/events.md`；`applications/jpos.work/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |

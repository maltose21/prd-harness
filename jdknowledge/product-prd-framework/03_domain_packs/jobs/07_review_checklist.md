# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 域归属 | Blocker | 需求确实改变任务、过期、预警、回刷、补偿或统计；若改变账本规则、豆池预算或兑换订单，转对应域。 | `applications/points-expire/system_facts/responsibilities.md`；`applications/jingbean_erp/system_facts/responsibilities.md`；`applications/fin-point-mall/system_facts/responsibilities.md` |
| 批次范围 | Blocker | 批量任务写明任务号、批次、日期、月份、用户、活动或计划范围。 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md`；`applications/jbeanAccount/system_facts/business-rules.md` |
| 状态机 | Blocker | 有初始化、锁定、成功、失败、重试、解锁、清理或回滚等状态说明。 | `applications/jingbean.dataBack.worker/system_facts/data-model.md`；`applications/jpos.work/system_facts/business-rules.md` |
| 过期扣减 | Blocker | 写清余额查询、扣减请求、年度记录、失败重试、余额对账和通知。 | `applications/points-expire/system_facts/business-rules.md` |
| 预警触达 | Major | 写清触发条件、时间窗口、活动状态、开关、收件人和通道。 | `applications/jpos.work/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 统计回跑 | Major | 写清消息过滤、回跑月份、保存/更新幂等、结果验收和异常提示。 | `applications/jingbean-data-work/system_facts/business-rules.md`；`applications/jingbean-data-work/system_facts/common-risks.md` |
| 客服查询 | Major | 写清用户/订单/流水查询条件、可查周期、普通豆/营销豆拆分和空态。 | `docs/training/raw-prds/03-客服运维查询工具优化.md`；`applications/newsoa.jpos/system_facts/common-risks.md` |
| 训练样例对照 | Major | 过期对照 #00/#10，预警对照 #08，导出/补录对照 #16，客服查询对照 #03；测试集 PRD 不作为训练对照。 | `docs/training/raw-prds/00-京豆大盘规则-0401.txt`；`docs/training/raw-prds/10-逆向退款内容改造.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`；`docs/training/raw-prds/16-京豆优化需求.md`；`docs/training/raw-prds/03-客服运维查询工具优化.md` |

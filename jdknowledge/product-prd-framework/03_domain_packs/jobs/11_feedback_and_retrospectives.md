# 11 反馈与复盘

| 日期 | 需求 | 问题类型 | 处理结果 | 是否回写 |
|---|---|---|---|---|
| 2026-08-29 | P3 jobs 域包初始化 | 域边界 | 将实时账本、预算账户和兑换订单排除，只保留过期、预警、任务、补偿、回刷和统计；依据 `applications/points-expire/system_facts/responsibilities.md`、`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/responsibilities.md`。 | 已回写本域包 |
| 2026-08-29 | P3 jobs 域包初始化 | 写作铁律 | 过期扣减按消费写链路写，活动/豆池预警按触发条件和收件人写，任务补偿按状态机和范围写；依据 `applications/points-expire/system_facts/business-rules.md`、`applications/jpos.work/system_facts/business-rules.md`、`applications/jingbean.dataBack.worker/system_facts/business-rules.md`。 | 已回写本域包 |
| 2026-08-29 | P3 jobs 域包初始化 | 样例校准 | 用 #08 校验预警树，用 #03/#16 校验查询导出和补录，用 #00/#10 校验过期口径；依据 `docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`、`docs/training/raw-prds/03-客服运维查询工具优化.md`、`docs/training/raw-prds/16-京豆优化需求.md`、`docs/training/raw-prds/00-京豆大盘规则-0401.txt`。 | 已回写本域包 |

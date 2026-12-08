# 11 反馈与复盘

| 日期 | 需求 | 问题类型 | 处理结果 | 是否回写 |
|---|---|---|---|---|
| 2026-08-29 | P3 budget 域包初始化 | 域边界 | 明确 budget 只管预算账户、豆池、调用方、财务同步；用户发扣豆、预警调度、兑换订单转出；依据 `applications/jingbean_erp/system_facts/responsibilities.md`、`applications/jifen-soa/system_facts/responsibilities.md`、`applications/jpos.work/system_facts/responsibilities.md`。 | 已回写本域包 |
| 2026-08-29 | P3 budget 域包初始化 | 写作铁律 | 固化“调用方 + 业务关系”两步、“豆池扣减参数完整”、“比对异步”三条硬规则；依据 `applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/common-risks.md`。 | 已回写本域包 |
| 2026-08-29 | P3 budget 域包初始化 | 样例校准 | 用 #18 校验接入树，用 #08 校验豆池预警和每日上限，用 #05 校验活动创建资料边界；依据 `docs/training/raw-prds/18-风控线索确认发京豆.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`、`docs/training/raw-prds/05-活动创建申请流程全线上化.md`。 | 已回写本域包 |

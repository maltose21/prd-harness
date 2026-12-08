# jobs 域知识包

本域面向“过期扣减、过期查询、活动到期/豆池预警、任务调度、失败补偿、数据回刷、收支统计回跑”类 PRD，来源为 P2 已重提的 jobs 仓系统事实与京豆训练 PRD。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 jobs。
2. 再读 `03_requirement_taxonomy.md` 判定是决策类、状态流转类、消费写类还是展示聚合类。
3. 涉及过期、预警、回刷补偿时，必须走 `05_decision_trees.md`。
4. 写 PRD 前检查 `06_prd_writing_rules.md` 和 `09_common_mistakes.md`。
5. 需要追源码事实时，从 `10_system_fact_links.md` 进入具体仓。

## 主要来源

- P2 system facts：`applications/points-expire/system_facts/`、`applications/jpos.work/system_facts/`、`applications/jingbean.dataBack.worker/system_facts/`、`applications/jbeanAccount/system_facts/`、`applications/jingbean-data-work/system_facts/`、`applications/newsoa.jpos/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/00-京豆大盘规则-0401.txt`、`docs/training/raw-prds/03-客服运维查询工具优化.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`、`docs/training/raw-prds/10-逆向退款内容改造.md`、`docs/training/raw-prds/16-京豆优化需求.md`

## 已知边界

- jobs 域不替代 finance 的账本规则，也不替代 budget 的豆池预算管理；它只描述任务怎样触发、筛选、执行、重试、补偿、统计和提醒。来源：`applications/points-expire/system_facts/responsibilities.md`、`applications/jingbean_erp/system_facts/responsibilities.md`。

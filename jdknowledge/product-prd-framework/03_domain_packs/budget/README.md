# budget 域知识包

本域面向“京豆活动预算、业务账户、豆池余额缓存、调用方管理、调用方与业务关系、财务/组织信息同步”类 PRD，来源为 P2 已重提的 budget 仓系统事实与京豆训练 PRD。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 budget。
2. 再读 `03_requirement_taxonomy.md` 选择决策类、状态流转类、消费写类或展示聚合类骨架。
3. 涉及新活动、调用方接入、豆池扣减或比对时，必须走 `05_decision_trees.md`。
4. 写 PRD 前检查 `06_prd_writing_rules.md` 和 `09_common_mistakes.md`。
5. 需要追源码事实时，从 `10_system_fact_links.md` 进入具体仓。

## 主要来源

- P2 system facts：`applications/jingbean_erp/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/05-活动创建申请流程全线上化.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`、`docs/training/raw-prds/18-风控线索确认发京豆.md`

## 已知边界

- budget 域不直接发豆扣豆，不替代活动规则运营页面，也不承接积分商城兑换订单；来源：`applications/jingbean_erp/system_facts/responsibilities.md`。

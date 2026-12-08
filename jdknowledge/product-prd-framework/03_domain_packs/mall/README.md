# mall 域知识包

本域面向“新积分商城兑换订单、通兑外部接入、外部积分适配、积分发放/消费/回滚、兑换记录和积分统计”类 PRD，来源为 P2 已重提的 mall 仓系统事实与京豆训练 PRD。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 mall。
2. 再读 `03_requirement_taxonomy.md` 选择决策类、状态流转类、消费写类或展示聚合类骨架。
3. 涉及兑换、取消、回滚、外部接入或积分风控时，必须走 `05_decision_trees.md`。
4. 写 PRD 前检查 `06_prd_writing_rules.md` 和 `09_common_mistakes.md`。
5. 需要追源码事实时，从 `10_system_fact_links.md` 进入具体仓。

## 主要来源

- P2 system facts：`applications/fin-point-mall/system_facts/`、`applications/point-shop-sep/system_facts/`、`applications/point-shop-sep-score/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/02-联调需求登记ET.md`、`docs/training/raw-prds/00-京豆大盘规则-0401.txt`

## 已知边界

- 训练 PRD 中直接写积分商城兑换的样例较少；本域规则以 P2 源码事实为主，训练样例只用于“外部接入需要积分查询/发放/交易记录/兑换”和“京豆可兑换权益”的需求形态校准。来源：`docs/training/raw-prds/02-联调需求登记ET.md`、`docs/training/raw-prds/00-京豆大盘规则-0401.txt`。

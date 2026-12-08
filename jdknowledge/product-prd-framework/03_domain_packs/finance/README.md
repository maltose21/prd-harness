# finance 域知识包

本域面向“京豆核心账户、发扣退查、抵扣规则、营销豆、POP 商家京豆、运营规则后台、余额同步”类 PRD，来源为 P2 已重提的 finance 仓系统事实与京豆训练 PRD。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 finance。
2. 再读 `03_requirement_taxonomy.md` 选择决策类、状态流转类、消费写类或展示聚合类骨架。
3. 涉及抵扣、逆向、POP 商家京豆时，必须走 `05_decision_trees.md`。
4. 写 PRD 前检查 `06_prd_writing_rules.md` 和 `09_common_mistakes.md`。
5. 需要追源码事实时，从 `10_system_fact_links.md` 进入具体仓。

## 主要来源

- P2 system facts：`applications/jifen-soa/system_facts/`、`applications/jingbean-core/system_facts/`、`applications/bean-deduction-rule/system_facts/`、`applications/marketingbeans/system_facts/`、`applications/pop-bean/system_facts/`、`applications/pop-bean-man/system_facts/`、`applications/jingbean-binlake/system_facts/`、`applications/newadmin.jpos/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/09-SKU维度抵扣.md`、`docs/training/raw-prds/10-逆向退款内容改造.md`

## 已知边界

- `asset`、`asset-shop` 源码未到；plus 回滚流水相关内容不进入本域规则正文，依据 `docs/PROGRESS.md` 的阻塞说明处理。

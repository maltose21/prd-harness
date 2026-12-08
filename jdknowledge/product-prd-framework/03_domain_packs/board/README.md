# board 域知识包

本域面向“京豆数据看板、活动/用户/业务统计、实时数据、告警记录、前端筛选与下载”类 PRD，来源为 P2 已重提的 `jpos-board`、`jpos-board-frontend` 系统事实与京豆训练 PRD 中的统计/预警样本。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 board；来源：`applications/jpos-board/system_facts/responsibilities.md`、`applications/jpos-board-frontend/system_facts/responsibilities.md`。
2. 数据看板类需求优先按 `03_requirement_taxonomy.md` 的展示聚合类处理；来源：`applications/jpos-board/system_facts/business-rules.md`、`applications/jpos-board-frontend/system_facts/business-rules.md`。
3. 新增指标、筛选、下载或告警记录展示前，先走 `05_decision_trees.md`；来源：`applications/jpos-board/system_facts/common-risks.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`。
4. 写 PRD 前检查 `06_prd_writing_rules.md` 和 `09_common_mistakes.md`；来源：`applications/jpos-board-frontend/system_facts/common-risks.md`。
5. 需要追系统事实时，从 `10_system_fact_links.md` 进入具体仓；来源：`capability-map/p2-capability-inbox.yaml`。

## 主要来源

- P2 system facts：`applications/jpos-board/system_facts/`、`applications/jpos-board-frontend/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/04-京豆能力向上收口.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`

## 已知边界

- board 只承接看板展示、统计查询、筛选、下载和告警记录查询，不生成原始京豆流水、不执行发豆扣豆、不维护活动规则；来源：`applications/jpos-board/system_facts/responsibilities.md`、`applications/jpos-board-frontend/system_facts/responsibilities.md`。

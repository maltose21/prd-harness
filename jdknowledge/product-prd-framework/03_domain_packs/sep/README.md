# sep 域知识包

本域面向“积分商城老架构兑换、活动商品、兑换限制、商家侧取消、积分/京豆中间层适配、迁移调度和活动状态任务”类 PRD，来源为 P2 已重提的 `jd-sep`、`jposMiddleware`、`dispatchsvc` 系统事实与京豆训练 PRD #04。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 sep；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/responsibilities.md`、`applications/dispatchsvc/system_facts/responsibilities.md`。
2. 兑换、取消、限制、活动商品需求必须走 `05_decision_trees.md` 的新老链路和库存口径判断；来源：`applications/jd-sep/system_facts/business-rules.md`。
3. 抵扣渠道、普通豆过期、逆向可退量、活动特殊过期配置需求先看中间层事实；来源：`applications/jposMiddleware/system_facts/business-rules.md`。
4. 迁移、活动状态、预警任务和冻结字段修复需求先看调度事实；来源：`applications/dispatchsvc/system_facts/business-rules.md`。
5. 写 PRD 前检查 `06_prd_writing_rules.md`：sep 是京豆/积分消费方和适配方，不是京豆账本持有方；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/responsibilities.md`。

## 主要来源

- P2 system facts：`applications/jd-sep/system_facts/`、`applications/jposMiddleware/system_facts/`、`applications/dispatchsvc/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/04-京豆能力向上收口.md`

## 已知边界

- sep 不持有京豆账本最终余额，不写“京豆记账规则”；如需求涉及余额、发放、扣减、回滚到账本，应写 sep 调用/适配/消费哪类能力，并路由 finance 核实账本规则；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/responsibilities.md`。

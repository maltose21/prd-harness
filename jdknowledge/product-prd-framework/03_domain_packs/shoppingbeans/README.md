# shoppingbeans 域知识包

本域面向“购物返豆、Plus/黔货出山返豆计算、订单/退款返豆台账、ACF 台账、返豆黑名单、商业化积分查询、订单发豆列表和消息重复处理”类 PRD，来源为 P2 已重提的 `admin.shoppingbeans.jd.local` 系统事实与训练 PRD #11/#12/#13/#14/#17/#19。

## 使用入口

1. 先读 `01_scope_and_boundary.md` 判断需求是否属于 shoppingbeans；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`。
2. 黑名单、场景屏蔽、Plus/大盘拆分需求必须走 `05_decision_trees.md`；来源：`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`、`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`、`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`、`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md`。
3. 订单实返、预返、退款和订单后金额变化影响返豆，先看计算与台账事实；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`。
4. 批量查询、异步查询、订单/退款消息重复处理，先检查入参、异步状态和台账一致性；来源：`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`、`applications/admin.shoppingbeans.jd.local/system_facts/events.md`。

## 主要来源

- P2 system facts：`applications/admin.shoppingbeans.jd.local/system_facts/`
- 能力映射：`capability-map/p2-capability-inbox.yaml`
- 训练 PRD：`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`、`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`、`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`、`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md`、`docs/training/raw-prds/17-PC非PLUS购物返豆主动领取.md`、`docs/training/raw-prds/19-东咚团屏蔽返京豆.md`

## 已知边界

- shoppingbeans 处理购物返豆计算、台账和黑名单，不负责积分商城商品兑换，不作为京豆核心账本，不定义 POP 商家京豆计划；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`。

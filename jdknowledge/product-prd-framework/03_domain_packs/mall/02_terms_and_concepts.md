# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 兑换订单 | 用户在新积分商城完成权益兑换后形成的订单记录。 | `applications/fin-point-mall/system_facts/responsibilities.md`；`applications/fin-point-mall/system_facts/data-model.md` | 与普通京豆账本交易分开。 |
| 可取消校验 | 用户发起取消前判断订单是否允许取消。 | `applications/fin-point-mall/system_facts/business-rules.md` | 取消前要同时校验用户授权。 |
| 混合支付取消 | 兑换订单同时涉及积分与支付时的取消判断。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` | 需同时看积分、支付、商品类型等状态。 |
| 兑换限制 | 活动或活动商品同步到新订单域后的限制数据。 | `applications/fin-point-mall/system_facts/capabilities.md`；`applications/fin-point-mall/system_facts/data-model.md` | 老活动商品同步要区分新旧数据源。 |
| 订单日志 | 兑换订单的操作和状态记录。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/data-model.md` | 审计需求优先走日志查询。 |
| 通兑 | 面向外部接入方的积分兑换、记录查询和回滚能力。 | `applications/point-shop-sep/system_facts/responsibilities.md`；`applications/point-shop-sep/system_facts/capabilities.md` | 存在异步兑换和延迟订单。 |
| 外部积分供应商 | 通兑适配层对接的外部积分来源或消费方。 | `applications/point-shop-sep/system_facts/capabilities.md` | mall 不维护供应商内部余额权威。 |
| 积分渠道 | 积分发放、消费、回滚时用于区分来源和风控的渠道。 | `applications/point-shop-sep-score/system_facts/responsibilities.md`；`applications/point-shop-sep-score/system_facts/data-model.md` | 回滚需校验渠道风控规则。 |
| 积分池 | 积分渠道/场景下的积分资源池。 | `applications/point-shop-sep/system_facts/capabilities.md` | 与京豆预算豆池不是同一能力。 |
| 消费回滚 | 对已消费积分做逆向退回的动作。 | `applications/point-shop-sep-score/system_facts/business-rules.md` | 必须区分消费回滚和收入回滚。 |
| 收入回滚 | 对已发放积分做逆向撤回的动作。 | `applications/point-shop-sep-score/system_facts/business-rules.md` | 发放类需求必须有幂等键。 |
| 计划名回滚 | 按计划名维度回滚扣减积分。 | `applications/point-shop-sep-score/system_facts/business-rules.md` | 计划名是关键业务维度。 |
| 延迟订单 | 外部通兑兑换异步处理后可能延迟完成的订单。 | `applications/point-shop-sep/system_facts/common-risks.md` | PRD 要写查询与补偿。 |
| 积分变化统计 | 积分发放、消费、回滚后的用户/计划/商品维度统计。 | `applications/point-shop-sep-score/system_facts/capabilities.md`；`applications/point-shop-sep-score/system_facts/data-model.md` | 展示需声明检索数据与明细数据口径和刷新时效。 |

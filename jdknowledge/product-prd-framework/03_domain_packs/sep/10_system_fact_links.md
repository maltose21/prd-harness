# 10 系统事实链接

| 能力 | 主仓 | 辅仓 | system_facts 路径 | 状态 |
|---|---|---|---|---|
| 积分商城老架构兑换/活动商品/积分操作 | `jd-sep` | `fin-point-mall`、`point-shop-sep-score`、`point-shop-sep` | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/capabilities.md`；`applications/jd-sep/system_facts/common-risks.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 兑换限制与取消规则分流 | `jd-sep` | `fin-point-mall` | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/data-model.md`；`applications/jd-sep/system_facts/events.md` | P2 已重提，写 PRD 时必须判新老链路 |
| JPOS 中间层京豆/积分适配 | `jposMiddleware` | `jifen-soa`、`bean-deduction-rule`、`points-expire` | `applications/jposMiddleware/system_facts/responsibilities.md`；`applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/capabilities.md`；`applications/jposMiddleware/system_facts/common-risks.md` | P2 已重提，sep 只写适配和查询边界 |
| 普通豆过期、规则表达式和逆向可退量查询 | `jposMiddleware` | `jifen-soa`、`bean-deduction-rule`、`points-expire` | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/data-model.md`；`applications/jposMiddleware/system_facts/events.md` | P2 已重提，查询条件需按积分类型/订单/用户/商品补齐 |
| 积分/京豆迁移调度与消息消费 | `dispatchsvc` | `marketingbeans`、`jd-sep` | `applications/dispatchsvc/system_facts/responsibilities.md`；`applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/capabilities.md`；`applications/dispatchsvc/system_facts/common-risks.md` | P2 已重提；跨仓具体调用方在能力图中仍需按消费方复核 |
| 活动状态、预警活动和冻结字段修复任务 | `dispatchsvc` | `marketingbeans`、`jd-sep` | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/data-model.md`；`applications/dispatchsvc/system_facts/events.md` | P2 已重提，写调度类 PRD 时必须有重试和比对 |

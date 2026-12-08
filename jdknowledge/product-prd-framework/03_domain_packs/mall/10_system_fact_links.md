# 10 系统事实链接

| 能力 | 主仓 | 辅仓 | system_facts 路径 | 状态 |
|---|---|---|---|---|
| 新积分商城兑换订单域 | `fin-point-mall` | `jd-sep`、`point-shop-sep-score` | `applications/fin-point-mall/system_facts/responsibilities.md`；`applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/capabilities.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 通兑平台与外部积分适配 | `point-shop-sep` | `point-shop-sep-score`、`jd-sep`、`jifen-soa` | `applications/point-shop-sep/system_facts/responsibilities.md`；`applications/point-shop-sep/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/capabilities.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 积分发放/消费/回滚与风控 SaaS | `point-shop-sep-score` | `point-shop-sep`、`jd-sep`、`fin-point-mall` | `applications/point-shop-sep-score/system_facts/responsibilities.md`；`applications/point-shop-sep-score/system_facts/business-rules.md`；`applications/point-shop-sep-score/system_facts/capabilities.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 普通京豆核心账本衔接 | `jingbean-core` | `jifen-soa` | `applications/jingbean-core/system_facts/responsibilities.md`；`applications/jifen-soa/system_facts/responsibilities.md` | 跨域引用，用于阻断 mall 越界写京豆账本规则 |
| 老积分商城入口衔接 | `jd-sep` | `fin-point-mall`、`point-shop-sep-score` | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jd-sep/system_facts/capabilities.md` | 跨域引用，用于新老链路职责判断 |

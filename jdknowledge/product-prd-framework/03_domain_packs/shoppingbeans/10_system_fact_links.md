# 10 系统事实链接

| 能力 | 主仓 | 辅仓 | system_facts 路径 | 状态 |
|---|---|---|---|---|
| 购物返豆计算与台账 | `admin.shoppingbeans.jd.local` | `jifen-soa`、`jingbean_erp` | `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| Plus/黔货出山等业务线返豆计算 | `admin.shoppingbeans.jd.local` | 京豆/积分发放服务 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` | P2 已重提，写 PRD 时必须拆业务线 |
| 订单/退款 ACF 台账 | `admin.shoppingbeans.jd.local` | ACF 台账库、京豆/积分发放服务 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/events.md` | P2 已重提，退款逆向必须同步台账 |
| 商业化积分异步查询和订单发豆列表查询 | `admin.shoppingbeans.jd.local` | 商品/SKU 积分配置、手工采集服务 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`；`applications/admin.shoppingbeans.jd.local/system_facts/data-model.md` | P2 已重提，批量查询需控制入参 |
| 手工采集、返利活动规则和文件日志 | `admin.shoppingbeans.jd.local` | 后台查询、订单任务 | `applications/admin.shoppingbeans.jd.local/system_facts/data-model.md`；`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md` | P2 已重提，写配置/后台需求时需补操作人和状态 |
| 订单完成/退款消息重复处理 | `admin.shoppingbeans.jd.local` | 订单消息、退款消息 | `applications/admin.shoppingbeans.jd.local/system_facts/events.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` | P2 已重提，写消息类 PRD 时必须补幂等和重试 |

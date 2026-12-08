# 01 范围与边界

## 本域管什么

- 积分商城老架构兑换订单查询、提交分流、取消、活动商品、兑换限制、商家侧服务和积分操作；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jd-sep/system_facts/capabilities.md`。
- 老链路与新积分商城链路之间的兑换提交、兑换限制和取消分流，PRD 必须写清走新链路、老链路还是两者协作；来源：`applications/jd-sep/system_facts/business-rules.md`、`applications/jd-sep/system_facts/capabilities.md`。
- JPOS 中间层的京豆/积分适配，包括抵扣渠道、规则表达式、普通豆过期查询、订单逆向可退量和活动规则参数校验；来源：`applications/jposMiddleware/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/business-rules.md`。
- 数据迁移、活动规则状态、预警活动、营销豆冻结原交易码修复、收入/消费豆迁移和数据比对任务；来源：`applications/dispatchsvc/system_facts/responsibilities.md`、`applications/dispatchsvc/system_facts/business-rules.md`。

## 本域不管什么

- 不负责京豆核心账本余额，不定义最终发扣退账本规则；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/responsibilities.md`。
- 不重复实现新积分商城订单域；新链路订单编排、取消校验和商城 DDD 订单域应路由 mall 复核；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jd-sep/system_facts/capabilities.md`。
- 不作为非商城积分 SaaS 规则全量管理系统，不直接提供前端页面，不作为通用报表系统；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/responsibilities.md`、`applications/dispatchsvc/system_facts/responsibilities.md`。
- 不把购物返豆、PLUS 黑名单、订单返豆台账写进 sep；这类需求进入 shoppingbeans；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`、`applications/jd-sep/system_facts/responsibilities.md`。

## 上下游边界

- 兑换链路上游来自 C 端、商家端、外部查询调用方和新积分商城协作，下游包含新积分商城、积分 SaaS、库存、物流、优惠券和积分服务；来源：`applications/jd-sep/system_facts/capabilities.md`。
- 中间层上游来自积分商城/老 JPOS 调用方，下游调用抵扣规则、过期查询和京豆基础能力；来源：`applications/jposMiddleware/system_facts/capabilities.md`、`applications/jposMiddleware/system_facts/events.md`。
- 调度链路上游来自迁移消息和定时任务，下游写目标流水、账户和比对结果；来源：`applications/dispatchsvc/system_facts/capabilities.md`、`applications/dispatchsvc/system_facts/events.md`。
- 涉及伊藤、兑鸥、京喜、青绿等迁移消息时，必须先识别业务线独立链路，不能用通用迁移口径一笔带过；来源：`applications/dispatchsvc/system_facts/business-rules.md`、`applications/dispatchsvc/system_facts/common-risks.md`。

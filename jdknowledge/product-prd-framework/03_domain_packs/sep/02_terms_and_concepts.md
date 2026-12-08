# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 积分商城老架构 | 承接兑换查询、提交分流、取消、活动商品、商家侧服务和积分操作的老链路。 | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jd-sep/system_facts/capabilities.md` | 写 PRD 时必须判断是否仍走老链路，不能默认新老一致。 |
| 新老链路分流 | 兑换提交、限制和取消会按开关、业务规则或状态分到老链路或新积分商城链路。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/capabilities.md` | 需求必须写清分流条件、兜底和影响范围。 |
| 活动商品 | 积分商城兑换活动中的商品对象。 | `applications/jd-sep/system_facts/data-model.md`；`applications/jd-sep/system_facts/responsibilities.md` | 与库存、兑换限制和取消链路强相关。 |
| 商家侧取消 | 商家侧触发的兑换取消能力。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/data-model.md` | 要写取消条件、积分/库存后续处理和用户可见结果。 |
| 取消不退库存 | 某些业务组取消兑换后不归还库存的特殊口径。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/common-risks.md` | 取消需求必须明确库存归还或不归还。 |
| 京豆/积分中间层 | 对上层系统统一封装抵扣渠道、规则表达式、过期查询和逆向可退量查询的适配层。 | `applications/jposMiddleware/system_facts/responsibilities.md`；`applications/jposMiddleware/system_facts/capabilities.md` | 它是适配和防腐，不是最终账本。 |
| 积分类型 | 中间层查询渠道和规则时用于区分普通京豆与其他积分类型的条件。 | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` | 非京豆积分不能按京豆规则写。 |
| 普通豆过期查询 | 通过中间层适配的普通豆过期数量查询能力。 | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/capabilities.md` | 只描述查询/适配，不写账本过期规则。 |
| 逆向可退量 | 按订单、用户和商品维度查询逆向场景可退的发放数量。 | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` | 逆向 PRD 必须写齐订单、用户、商品维度。 |
| 迁移调度 | 消费多业务线迁移消息或定时任务，处理收入/消费豆迁移、活动状态和冻结字段修复。 | `applications/dispatchsvc/system_facts/responsibilities.md`；`applications/dispatchsvc/system_facts/capabilities.md` | 必须写任务范围、重试、比对和异常处理。 |
| 伊藤迁移链路 | 伊藤消费豆迁移有独立监听链路。 | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` | 涉及兑换、库存、迁移时需单独自查是否影响伊藤。 |

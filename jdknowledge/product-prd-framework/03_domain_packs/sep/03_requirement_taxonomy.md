# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断兑换是否可提交、取消是否可处理、走新链路还是老链路、渠道/积分类型适用哪条规则。 | 写清场景、业务组、活动商品、积分类型、分流条件、不可用原因、兜底和新旧差异。 | 只写“支持兑换/取消”，漏新老链路、活动商品例外、业务组特殊口径。 | `product-prd-framework/02_requirement_taxonomy/requirement_types.md`；`applications/jd-sep/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/business-rules.md` |
| 状态流转类 | 涉及兑换订单状态、取消结果、混合支付回滚状态、活动状态任务、迁移任务状态或 MQ 消费。 | 写清触发来源、处理中、成功、失败、重复触发、重试、终态和用户/运营可见结果。 | 把取消或迁移写成同步成功；漏任务失败、重复消息和活动状态终态。 | `applications/jd-sep/system_facts/data-model.md`；`applications/dispatchsvc/system_facts/data-model.md`；`applications/dispatchsvc/system_facts/events.md` |
| 消费写类 | 会真实提交兑换、取消兑换、操作积分、写迁移流水/账户、修复冻结原交易码或构造目标流水。 | 写清原单/原交易、用户、商品、积分类型、库存口径、幂等、写入范围、对账和补偿。 | 把 sep 写成京豆账本；漏库存归还口径；漏原交易和字段映射。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` |
| 展示聚合类 | 查询兑换订单列表/详情、可退量、普通豆过期数、抵扣渠道/规则表达式、迁移任务状态或数据比对结果。 | 写清查询条件、数据来源、分页/明细、展示字段、异常提示、数据延迟和不可查原因。 | 只写“展示订单/过期数”，漏积分类型、订单+用户+商品、规则表达式和异常码。 | `applications/jd-sep/system_facts/data-model.md`；`applications/jposMiddleware/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/data-model.md` |

## 域内叠加规则

- 兑换需求通常是“决策类 + 消费写类 + 状态流转类”：先判断新老链路和限制，再写提交/取消写入，最后写订单状态和库存/积分结果；来源：`applications/jd-sep/system_facts/business-rules.md`、`applications/jd-sep/system_facts/data-model.md`。
- 中间层查询需求通常是“决策类 + 展示聚合类”：先判断积分类型、渠道和规则，再写查询条件和返回解释；来源：`applications/jposMiddleware/system_facts/business-rules.md`、`applications/jposMiddleware/system_facts/common-risks.md`。
- 迁移/调度需求通常是“状态流转类 + 消费写类”：先写消息/任务状态，再写数据映射、修复范围、重试和对账；来源：`applications/dispatchsvc/system_facts/business-rules.md`、`applications/dispatchsvc/system_facts/common-risks.md`。

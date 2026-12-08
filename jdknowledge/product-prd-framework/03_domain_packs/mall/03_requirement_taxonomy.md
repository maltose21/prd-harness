# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断订单是否可取消、是否命中兑换限制、是否限流、是否通过积分渠道风控。 | 写清用户身份、订单状态、商品类型、支付/积分状态、限制规则、风控结果和不可操作原因。 | 混合支付取消只看支付不看积分；限流只写失败不写提示。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/fin-point-mall/system_facts/business-rules.md`；`applications/point-shop-sep-score/system_facts/business-rules.md` |
| 状态流转类 | 涉及兑换订单创建、取消、延迟订单、活动商品同步、积分回滚、日志状态。 | 写清订单生命周期、异步处理、同步来源、取消步骤、成功/失败终态和日志。 | 把异步兑换写成立即成功；漏订单日志；新旧活动商品同步混用。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/fin-point-mall/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 消费写类 | 会发放、消费、回滚积分，或对外部积分兑换产生真实权益变化。 | 写清操作类型、业务类型、幂等键、计划名、风控、对账、失败补偿和隐私授权。 | 消费回滚和收入回滚混写；缺幂等键；手机号查询无授权脱敏。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/point-shop-sep-score/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 展示聚合类 | 展示兑换记录、订单日志、用户积分余额/流水、积分变化统计、计划或商品维度统计。 | 写清数据源、分页、查询条件、用户/计划/商品维度、刷新时效、空态和权限。 | 只写“展示记录”不写分页；余额和流水来源不清；统计口径缺维度。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/fin-point-mall/system_facts/business-rules.md`；`applications/point-shop-sep-score/system_facts/capabilities.md` |

## 域内叠加规则

- 外部接入通常是“消费写类 + 展示聚合类”：积分查询、发放、交易记录、兑换要成套写，不只写一个入口；来源：`docs/training/raw-prds/02-联调需求登记ET.md`、`applications/point-shop-sep/system_facts/capabilities.md`。
- 兑换取消通常是“决策类 + 状态流转类 + 消费写类”：先判能不能取消，再写取消步骤，再写积分/支付/库存补偿；来源：`applications/fin-point-mall/system_facts/business-rules.md`。
- 积分回滚通常是“消费写类 + 决策类”：先区分消费回滚/收入回滚，再校验重复和风控；来源：`applications/point-shop-sep-score/system_facts/business-rules.md`。

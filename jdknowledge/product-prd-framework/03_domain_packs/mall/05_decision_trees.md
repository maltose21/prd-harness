# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 接入树-1：是否外部积分体系接入 | 需求是否让外部业务接入积分查询、发放、交易记录或商城兑换？ | 是 → 走通兑/积分中台接入；否 → 判断是否为新兑换订单需求。 | 决定是否召回通兑平台和积分中台事实。 | `docs/training/raw-prds/02-联调需求登记ET.md`；`applications/point-shop-sep/system_facts/capabilities.md`；`applications/point-shop-sep-score/system_facts/capabilities.md` |
| 接入树-2：操作是查询、发放、消费还是兑换 | 外部业务要做哪类积分操作？ | 查询 → 写余额/流水来源；发放/消费 → 写幂等和风控；兑换 → 写异步订单和记录查询。 | 避免只开一个“积分接口”而漏能力组合。 | `applications/point-shop-sep/system_facts/business-rules.md`；`applications/point-shop-sep-score/system_facts/business-rules.md` |
| 接入树-3：是否涉及手机号查用户 | 外部接入是否用手机号查询用户？ | 是 → 写授权、脱敏、查询失败；否 → 按账户/用户标识查询。 | 防隐私合规和误查用户。 | `applications/point-shop-sep/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 兑换树-1：是否新订单域承接 | 需求是新链路兑换订单，还是老入口/老后台能力？ | 新订单域 → 走新订单域；老后台/老页面 → 转 sep；仅积分操作 → 转积分中台。 | 防止新老链路混写。 | `applications/fin-point-mall/system_facts/responsibilities.md`；`applications/point-shop-sep-score/system_facts/responsibilities.md` |
| 兑换树-2：是否要取消订单 | 用户或商家是否发起取消？ | 是 → 进入可取消校验；否 → 只写订单查询/日志/兑换流程。 | 决定是否涉及积分、支付、库存补偿。 | `applications/fin-point-mall/system_facts/business-rules.md` |
| 兑换树-3：是否混合支付 | 订单是否同时包含积分和支付？ | 是 → 同时检查商品类型、积分操作、支付状态；否 → 按单一积分兑换取消。 | 防止只看支付或只看积分导致错判。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
| 回滚树-1：回滚对象是什么 | 是消费回滚、收入回滚，还是按计划名回滚？ | 消费回滚 → 查原消费；收入回滚 → 查原发放；计划名回滚 → 计划名必填。 | 决定回滚方向和关键字段。 | `applications/point-shop-sep-score/system_facts/business-rules.md` |
| 回滚树-2：是否重复或风控不通过 | 原积分操作是否已回滚，渠道风控是否通过？ | 重复 → 幂等跳过；风控不通过 → 停止并提示；通过 → 执行回滚。 | 防重复回滚和违规回滚。 | `applications/point-shop-sep-score/system_facts/business-rules.md`；`applications/point-shop-sep-score/system_facts/common-risks.md` |
| 同步树-1：是否同步老活动/活动商品 | 需求是否要把老活动或活动商品限制同步到新订单域？ | 是 → 区分活动和活动商品，同步后校验新域限制；否 → 不改同步链路。 | 防止新旧数据源混用。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
| 统计树-1：是否展示积分变化统计 | 是否需要用户、计划或商品维度的积分变化统计？ | 需要 → 写维度、数据源、刷新时效；不需要 → 不引入统计能力。 | 防止兑换/回滚 PRD 无故扩展示。 | `applications/point-shop-sep-score/system_facts/capabilities.md`；`applications/point-shop-sep-score/system_facts/data-model.md` |

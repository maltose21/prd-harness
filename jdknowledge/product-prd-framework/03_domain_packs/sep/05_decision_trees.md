# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 树 1：兑换需求先判新老链路 | 需求是否涉及兑换提交、兑换限制、取消或活动商品？ | 是 → 判老链路、新链路或两者协作；否 → 继续看中间层或调度域。 | PRD 第一层写清系统归属和分流口径，避免把新链路能力写进老商城。 | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jd-sep/system_facts/business-rules.md` |
| 树 1：走通样本 #04 | #04 提到京豆兑换、京豆能力向上收口和业务方调用基础能力。 | 兑换/商城消费 → sep 写“调用/适配/分流”；京豆发扣退账本 → finance 核实。 | 输出“兑换消费方诉求”和“京豆基础能力诉求”两条边界，防止 sep 写账本。 | `docs/training/raw-prds/04-京豆能力向上收口.md`；`applications/jd-sep/system_facts/responsibilities.md` |
| 树 2：取消需求判库存和积分后果 | 取消是否涉及业务组特殊口径、库存归还、积分回滚或物流详情？ | 特殊业务组 → 写不退库存或特殊后果；普通取消 → 写库存/积分/物流后续处理；不涉及取消 → 跳过。 | 取消 PRD 必须有取消条件、库存口径、积分后果、用户可见状态和异常处理。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/common-risks.md` |
| 树 2：非京豆积分如何处理 | 需求是否涉及非京豆积分或积分 SaaS？ | 是 → 写积分类型和对应下游；否 → 按京豆消费方适配写。 | 非京豆积分不能套京豆账本、有效期或回滚规则。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/business-rules.md` |
| 树 3：中间层查询是否齐条件 | 需求查询渠道、规则表达式、过期数或逆向可退量时，是否写清积分类型、订单、用户、商品等条件？ | 条件齐 → 写查询与展示；条件缺 → 补齐后再写。 | 避免查错规则、查不出可退量或把适配层当账本。 | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` |
| 树 3：迁移/调度是否影响单独业务线 | 需求是否涉及兑鸥、京喜、青绿、伊藤或数据迁移？ | 涉及伊藤 → 单独自查；涉及其他迁移 → 写消息、任务、映射、比对和重试；不涉及 → 不套迁移清单。 | 调度类 PRD 输出任务边界、异常处理、比对口径和业务线差异。 | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` |

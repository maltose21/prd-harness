# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 范围归属 | Blocker | 明确是普通京豆、营销豆、抵扣规则、POP 商家京豆、运营后台或余额同步；兑换订单和豆池预算不得误归 finance。 | `applications/jifen-soa/system_facts/responsibilities.md`；`applications/jingbean_erp/system_facts/responsibilities.md`；`applications/fin-point-mall/system_facts/responsibilities.md` |
| 动作枚举 | Blocker | 发放、扣减、强扣、回滚、查询、展示、配置保存逐项拆开。 | `applications/jifen-soa/system_facts/business-rules.md` |
| 资损字段 | Blocker | 涉及写账时有用户、业务、活动/计划、原交易、豆量、原因、幂等语义和对账口径。 | `applications/jifen-soa/system_facts/common-risks.md`；`applications/pop-bean/system_facts/common-risks.md` |
| 抵扣拆分 | Blocker | 用豆需求写明站点、渠道、用户、SKU、费用项、上限、不可用原因和分摊明细。 | `applications/bean-deduction-rule/system_facts/business-rules.md`；`applications/jingbean-core/system_facts/common-risks.md` |
| 逆向过期 | Blocker | 退款/退货需求区分普通豆、营销豆、原豆是否过期，以及退回后有效期处理。 | `applications/marketingbeans/system_facts/business-rules.md`；`docs/training/raw-prds/10-逆向退款内容改造.md` |
| 异步补偿 | Major | 有处理中、失败、重试、重复消息、缓存同步延迟和用户可见提示。 | `applications/jingbean-binlake/system_facts/business-rules.md`；`applications/marketingbeans/system_facts/common-risks.md` |
| 后台权限 | Major | 后台配置、授权、任务补偿写明角色、管理员、审核/确认、操作记录。 | `applications/newadmin.jpos/system_facts/common-risks.md`；`applications/pop-bean-man/system_facts/business-rules.md` |
| 训练样例对照 | Major | 抵扣类对照 #09，逆向类对照 #10；测试集 PRD 不作为训练对照。 | `docs/training/raw-prds/09-SKU维度抵扣.md`；`docs/training/raw-prds/10-逆向退款内容改造.md` |

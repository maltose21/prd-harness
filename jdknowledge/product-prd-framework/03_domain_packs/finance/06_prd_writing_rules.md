# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| 写抵扣需求必须拆到 SKU 和费用项，不能只写整单可用豆和总抵扣额。 | 抵扣计算会拆到 SKU 和费用项，退款、对账、展示都依赖拆分明细。 | “本单可用 500 京豆”但不写哪些 SKU 可用、费用项如何分摊。 | `applications/jingbean-core/system_facts/business-rules.md`；`applications/bean-deduction-rule/system_facts/common-risks.md`；`docs/training/raw-prds/09-SKU维度抵扣.md` |
| 写逆向需求必须先写原交易、可退量、过期状态，再写回滚动作。 | 回滚与扣除是分离动作；无原交易或过期处理错误会重复退豆或规避过期。 | “退款后退还京豆”但不写原订单、原交易、退回数量和过期处理。 | `applications/jifen-soa/system_facts/business-rules.md`；`applications/marketingbeans/system_facts/common-risks.md`；`docs/training/raw-prds/10-逆向退款内容改造.md` |
| 写发豆、扣豆、强扣、回滚时必须拆成独立动作。 | 各动作入口、权限、失败和幂等不同，混写会导致研发无法判断资损边界。 | “处理用户京豆”同时包含发放、扣减、退回，但没有动作枚举。 | `applications/jifen-soa/system_facts/business-rules.md`；`applications/jifen-soa/system_facts/common-risks.md` |
| 写异步任务必须写处理中、失败、重试和最终一致性，不承诺同步完成。 | 营销豆回滚、POP 发豆、余额缓存和消息同步均有异步链路。 | “提交成功即余额更新”但实际依赖任务、消息或缓存同步。 | `applications/marketingbeans/system_facts/business-rules.md`；`applications/pop-bean/system_facts/events.md`；`applications/jingbean-binlake/system_facts/business-rules.md` |
| 写后台规则配置必须补权限、审核/确认、操作留痕和生效范围。 | 运营后台规则会影响活动生效、财务同步或高风险发扣豆动作。 | 只写新增配置项，不写谁能改、何时生效、历史活动是否受影响。 | `applications/newadmin.jpos/system_facts/common-risks.md`；`applications/pop-bean-man/system_facts/business-rules.md` |
| 写余额或流水展示必须声明数据源与刷新时效。 | 余额展示可能来自缓存，POP 明细可能被逻辑删除，展示不是天然实时。 | “展示用户最新余额/历史明细”但不写缓存延迟、可查周期或空态。 | `applications/jingbean-binlake/system_facts/common-risks.md`；`applications/pop-bean/system_facts/common-risks.md` |
| 写 PRD 时必须参考本域 Golden Case，先学习其需求分析深度、影响面完整性和风险识别充分性。 | Golden Case 是让 AI 输出稳定收敛的对照锚点；只读规则容易漏掉真实 PRD 的链路、异常和待确认写法。 | 只套模板写“支持 SKU 维度抵扣”，但没有对照案例补齐结算、订单、拆分、逆向、错误码和待确认项。 | `product-prd-framework/03_domain_packs/finance/08_golden_cases_index.md`；`product-prd-framework/05_golden_cases/GC-FIN-001/` |

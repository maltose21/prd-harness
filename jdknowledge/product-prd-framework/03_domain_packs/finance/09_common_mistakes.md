# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 把普通京豆和营销豆写成同一条退款/过期规则。 | 营销豆异步回滚、过期明细和缓存清理不同，可能退错或展示错。 | PRD 中只有“退京豆”，没有普通/营销区分。 | 分普通京豆、营销豆、混合交易三条链路写。 | `applications/marketingbeans/system_facts/responsibilities.md`；`applications/marketingbeans/system_facts/common-risks.md` |
| 只写整单抵扣总额，不写 SKU 和费用项。 | 退款、对账、拆单、黑名单场景无法追溯，易造成资损。 | PRD 没有商品可用范围、费用分摊和不可用原因。 | 增加 SKU 维度、费用项分摊、可用/不可用原因。 | `applications/bean-deduction-rule/system_facts/common-risks.md`；`docs/training/raw-prds/09-SKU维度抵扣.md` |
| 无原单回滚或不写原交易维度。 | 重复退豆、退错订单或无法对账。 | 逆向需求只有退款完成触发，没有原交易、用户和原因。 | 回滚前先写原订单、原交易、可退量查询、原因和幂等。 | `applications/jifen-soa/system_facts/common-risks.md` |
| 把异步任务写成即时成功。 | 用户余额、缓存、流水和后台状态短暂不一致，客诉口径错误。 | PRD 出现“保存/提交后立即到账/立即展示”。 | 改成处理中、成功、失败、重试、最终一致性。 | `applications/marketingbeans/system_facts/common-risks.md`；`applications/jingbean-binlake/system_facts/common-risks.md` |
| 漏写后台权限和操作留痕。 | 高风险规则被无权限人员改动，历史申请无法追溯。 | 配置需求只有新增/编辑字段，没有角色、审核、日志。 | 增加角色、管理员、审核确认、操作记录、逻辑停用。 | `applications/newadmin.jpos/system_facts/common-risks.md`；`applications/pop-bean-man/system_facts/common-risks.md` |
| 把缓存余额当成权威账本。 | 变更消息延迟或失败时，页面展示与账本不一致。 | 展示需求只写“展示余额”，没有刷新时效和失败兜底。 | 声明数据源、缓存延迟、重试和兜底查询入口。 | `applications/jingbean-binlake/system_facts/business-rules.md`；`applications/jingbean-binlake/system_facts/common-risks.md` |

# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 把过期扣减写成“到期清零”。 | 漏掉余额查询、扣减请求、年度记录、重试和对账，资损不可追。 | 需求没有批次、流水号、失败重试和余额比对。 | 按普通豆过期扣减完整链路补齐。 | `applications/points-expire/system_facts/business-rules.md`；`applications/points-expire/system_facts/common-risks.md` |
| 失败任务重试不限定范围。 | 解锁过大或重跑过大导致重复处理、覆盖统计或放大资损。 | PRD 使用“全部重跑/一键修复”但无任务号、日期、月份、用户范围。 | 增加任务状态、范围、锁定、执行人和回滚策略。 | `applications/jingbean.dataBack.worker/system_facts/common-risks.md`；`applications/jingbean-data-work/system_facts/common-risks.md` |
| 活动预警不写不提醒原因。 | 运营误以为所有活动都会收到提醒，实际受状态、窗口和开关影响。 | 只写“发送预警邮件”，没有活动状态、7 天窗口、开关。 | 增加命中条件和未命中说明。 | `applications/jpos.work/system_facts/common-risks.md` |
| 统计需求把消息漏数当页面问题。 | 修页面不能补回统计漏数，月度报表继续错。 | 需求只改展示，不查消息过滤和回跑口径。 | 补消息过滤、月度回跑、保存/更新幂等。 | `applications/jingbean-data-work/system_facts/business-rules.md`；`applications/jingbean-data-work/system_facts/common-risks.md` |
| 过期回滚按用户当前余额处理。 | 历史过期批次和余额快照被绕过，可能错补。 | PRD 没有原扣减批次和历史余额快照。 | 按原批次、年度/月度快照和流水回滚。 | `applications/jbeanAccount/system_facts/business-rules.md`；`applications/jbeanAccount/system_facts/common-risks.md` |
| 过期查询合并展示不拆普通豆和营销豆。 | 用户看到的将过期数量与实际扣减/提醒不一致。 | 文档只有“过期京豆数”，没有普通豆、营销豆拆分。 | 明确两类数据源、合并规则和差异提示。 | `applications/newsoa.jpos/system_facts/business-rules.md`；`docs/training/raw-prds/03-客服运维查询工具优化.md` |

# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 普通豆过期扣减 | 到期后批量计算用户应过期普通京豆，并通过账本扣减。 | `applications/points-expire/system_facts/responsibilities.md`；`applications/points-expire/system_facts/business-rules.md` | 过期本质是扣减动作，需写幂等、失败重试和对账。 |
| 过期查询 | 查询用户年底或区间内将过期的普通豆/营销豆。 | `applications/newsoa.jpos/system_facts/business-rules.md`；`applications/points-expire/system_facts/capabilities.md` | 合并展示需写普通豆和营销豆口径。 |
| 年度余额 | 支撑年度过期计算的历史余额快照。 | `applications/points-expire/system_facts/data-model.md`；`applications/jbeanAccount/system_facts/business-rules.md` | 不能直接用当前余额替代历史快照。 |
| 过期批次 | 一次过期计算、扣减或回滚的批量范围。 | `applications/jbeanAccount/system_facts/business-rules.md` | 回滚必须按原批次，不能按用户余额反推。 |
| 失败任务 | 执行失败、同步失败或状态未完成的任务记录。 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md` | 重试前要保留失败原因。 |
| 锁定任务 | 执行前被锁定以避免并发重复处理的任务。 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md`；`applications/jpos.work/system_facts/business-rules.md` | 解锁范围过大会引发重复处理。 |
| 数据回刷 | 对历史明细、统计、回收日数据或同步异常数据重新跑批修复。 | `applications/jingbean.dataBack.worker/system_facts/responsibilities.md`；`applications/jingbean-data-work/system_facts/business-rules.md` | 必须限定时间、用户、任务、月份或计划范围。 |
| 活动到期提醒 | 扫描即将到期或已到期活动，并向相关人员发送提醒。 | `applications/jpos.work/system_facts/business-rules.md` | 7 天内进行中活动是现有提醒筛选口径。 |
| 豆池余额预警 | 根据豆池余额风险触发咚咚/邮件提醒。 | `applications/jpos.work/system_facts/common-risks.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` | 开关关闭时不会提醒，收件人需写清。 |
| 任务过滤 | 任务执行前按规则过滤，未通过的任务不执行。 | `applications/newsoa.jpos/system_facts/business-rules.md` | PRD 要解释被过滤原因和是否可见。 |
| 收支统计 | 消费京豆流水消息后更新用户收支和月度统计。 | `applications/jingbean-data-work/system_facts/responsibilities.md` | 统计依赖消息过滤，漏消息会漏数。 |
| 月度回跑 | 按月份重新处理收支统计。 | `applications/jingbean-data-work/system_facts/business-rules.md` | 要限定月份和范围，避免覆盖正常统计。 |
| 触达对象 | 活动提醒、豆池预警或过期通知实际通知的人群。 | `applications/jpos.work/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` | 不写“通知相关人”，要列申请人、关注人、产品、研发等口径。 |

# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 过期树-1：需求是否影响过期扣减 | 是查询、提醒、扣减、回滚还是展示？ | 查询/展示 → 写数据源与口径；提醒 → 写窗口和触达对象；扣减/回滚 → 进入批次和幂等树。 | 防止把过期类需求都写成单一查询。 | `applications/points-expire/system_facts/responsibilities.md`；`docs/training/raw-prds/00-京豆大盘规则-0401.txt` |
| 过期树-2：普通豆还是营销豆 | 需求对象是普通豆、营销豆还是合并展示？ | 普通豆 → 走普通豆过期扣减/查询；营销豆 → 回 finance 营销豆过期；合并展示 → 两类口径并列。 | 决定系统边界和展示口径。 | `applications/points-expire/system_facts/responsibilities.md`；`applications/newsoa.jpos/system_facts/business-rules.md` |
| 过期树-3：是否发生真实扣减 | 需求只查将过期数量，还是要扣减过期豆？ | 只查询 → 不写账本扣减；要扣减 → 写余额查询、扣减请求、失败重试和对账。 | 避免把消费写动作漏成展示需求。 | `applications/points-expire/system_facts/business-rules.md`；`applications/points-expire/system_facts/common-risks.md` |
| 过期树-4：是否需要回滚 | 扣减后是否可能撤回、修复或补算？ | 需要 → 必须按原批次回滚；不需要 → 写不可回滚说明和对账。 | 防止按用户余额反推回滚。 | `applications/jbeanAccount/system_facts/business-rules.md`；`applications/jbeanAccount/system_facts/common-risks.md` |
| 预警树-1：预警对象是什么 | 是活动到期、豆池余额不足、每日发豆上限，还是任务失败？ | 活动/豆池 → 走活动预警；每日上限 → 写活动信息与收件人；任务失败 → 走补偿树。 | 区分运营预警和任务补偿。 | `applications/jpos.work/system_facts/business-rules.md`；`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md` |
| 预警树-2：是否命中现有筛选条件 | 活动是否进行中、是否在 7 天窗口、预警开关是否开启、是否有关注人邮箱？ | 命中 → 发送咚咚/邮件；未命中 → 不提醒并记录原因。 | 防止误承诺所有活动都会提醒。 | `applications/jpos.work/system_facts/common-risks.md`；`applications/jpos.work/system_facts/business-rules.md` |
| 补偿树-1：任务当前状态是什么 | 是失败、锁定、初始化、成功，还是状态未知？ | 失败 → 重试；锁定 → 评估解锁；初始化 → 可调度；成功 → 禁止重复处理；未知 → 先排查。 | 防重复回刷和并发处理。 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md` |
| 补偿树-2：补偿范围是否可限定 | 是否有任务号、批次、日期、月份、用户或计划范围？ | 有 → 执行限定范围补偿；没有 → 不启动批量重跑。 | 防止大范围误修数。 | `applications/jingbean.dataBack.worker/system_facts/common-risks.md`；`applications/jingbean-data-work/system_facts/common-risks.md` |
| 统计树-1：是查询导出还是统计回跑 | 需求是查询/导出历史数据，还是修复统计漏数？ | 查询/导出 → 写筛选条件和导出上限；回跑 → 写月份范围和更新幂等。 | 避免导出当前页或重复统计。 | `applications/jingbean-data-work/system_facts/business-rules.md`；`docs/training/raw-prds/16-京豆优化需求.md` |
| 客服查询树-1：是否涉及用户退豆溯源 | 是否要按用户和订单查询逆向退豆明细？ | 是 → 写近可查周期、普通豆/营销豆、已退/未退明细；否 → 按普通统计查询处理。 | 支撑客服定位客诉来源。 | `docs/training/raw-prds/03-客服运维查询工具优化.md`；`applications/newsoa.jpos/system_facts/business-rules.md` |

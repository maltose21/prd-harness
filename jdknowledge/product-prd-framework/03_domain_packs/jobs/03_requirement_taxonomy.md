# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断任务是否执行、活动是否提醒、消息是否过滤、过期是否可扣或可查。 | 写清筛选条件、时间窗口、开关、任务过滤原因、触达对象和不执行原因。 | 只写“满足条件提醒/执行”，漏活动状态、7 天窗口、开关、任务过滤原因。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jpos.work/system_facts/business-rules.md`；`applications/newsoa.jpos/system_facts/common-risks.md` |
| 状态流转类 | 涉及任务初始化、锁定、成功、失败、重试、解锁、清理、回滚。 | 写清状态机、触发动作、并发锁、失败重试、终态、人工介入和可见状态。 | 不写锁定状态；失败任务静默跳过；成功状态更新失败导致重复回刷。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jingbean.dataBack.worker/system_facts/business-rules.md`；`applications/jpos.work/system_facts/common-risks.md` |
| 消费写类 | 任务会扣减过期豆、回滚过期扣减、更新年度余额、写统计或重置任务状态。 | 写清批次、范围、幂等、流水号、对账、失败补偿和重跑影响。 | 把过期扣减当纯查询；不写批次；不写对账和失败重试。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/points-expire/system_facts/business-rules.md`；`applications/jbeanAccount/system_facts/common-risks.md` |
| 展示聚合类 | 展示过期数、任务状态、补偿结果、活动预警记录、收支统计、客服查询结果。 | 写清数据源、时间范围、统计口径、过滤条件、可查周期、空态和导出上限。 | 用实时余额代替统计；导出只导当前页；漏近 13 个月等可查范围。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jingbean-data-work/system_facts/business-rules.md`；`docs/training/raw-prds/03-客服运维查询工具优化.md`；`docs/training/raw-prds/16-京豆优化需求.md` |

## 域内叠加规则

- 过期类需求通常是“消费写类 + 状态流转类 + 展示聚合类”：先判过期批次与可扣范围，再写扣减/失败重试，最后写查询与通知；来源：`applications/points-expire/system_facts/business-rules.md`、`docs/training/raw-prds/00-京豆大盘规则-0401.txt`。
- 预警类需求通常是“决策类 + 展示聚合类”：先判是否触发，再写谁收到、文案、频次和关闭口径；来源：`applications/jpos.work/system_facts/business-rules.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`。
- 回刷类需求通常是“状态流转类 + 消费写类”：先锁定范围，再重置/重跑/更新成功，最后写追溯与防重复；来源：`applications/jingbean.dataBack.worker/system_facts/business-rules.md`。

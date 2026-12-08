# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断“能不能用豆/发豆/退豆/显示”，或需要按站点、渠道、用户、SKU、余额、活动规则选分支。 | 写清调用场景、用户/业务分群、规则优先级、不可用原因和新旧规则差异。 | 只写“满足条件可用”，漏掉余额不足、规则不可用、跨站点缓存、生效延迟。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/bean-deduction-rule/system_facts/business-rules.md`；`applications/jingbean-core/system_facts/common-risks.md` |
| 状态流转类 | 涉及退款/退货、回滚、过期、计划关闭、缓存同步、异步任务状态。 | 写清触发事件、处理中/成功/失败、重复消息、重试、终态和用户可见结果。 | 把异步任务写成同步完成；漏写过期豆不可恢复为可用豆；漏写失败状态。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/marketingbeans/system_facts/business-rules.md`；`applications/jingbean-binlake/system_facts/business-rules.md` |
| 消费写类 | 会真实改变用户京豆、营销豆、商家豆账户、计划预算、发放明细或回收明细。 | 写清写入动作、幂等语义、扣减顺序、原交易、资金/豆量守恒、失败补偿和对账。 | 发豆/扣豆/退豆混写；漏原单；漏幂等；只写成功路径。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jifen-soa/system_facts/business-rules.md`；`applications/pop-bean/system_facts/common-risks.md` |
| 展示聚合类 | 展示余额、过期豆、流水、抵扣试算、POP 日统计、用户可见明细或后台列表。 | 写清数据源、更新时间、普通豆/营销豆是否合并、字段口径、空态、失败降级。 | 把缓存当实时账本；漏逻辑删除导致历史不可查；漏分摊明细。 | `docs/prd-sources/thinking-patterns-framework.md`；`applications/jifen-soa/system_facts/common-risks.md`；`applications/pop-bean/system_facts/business-rules.md` |

## 域内叠加规则

- 配置/规则后台需求先按“决策类”写规则，再按“消费写类”补保存、审核、回滚和权限；来源：`applications/newadmin.jpos/system_facts/business-rules.md`、`applications/pop-bean-man/system_facts/business-rules.md`。
- 逆向需求通常是“状态流转类 + 消费写类”叠加，先判原交易和可退量，再写回滚写账和失败补偿；来源：`applications/jifen-soa/system_facts/business-rules.md`、`applications/marketingbeans/system_facts/common-risks.md`。
- 抵扣需求通常是“决策类 + 展示聚合类 + 消费写类”叠加，试算展示和最终扣减不能只写一层；来源：`applications/bean-deduction-rule/system_facts/business-rules.md`、`docs/training/raw-prds/09-SKU维度抵扣.md`。

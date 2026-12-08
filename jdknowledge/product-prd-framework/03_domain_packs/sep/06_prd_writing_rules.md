# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| sep 只写兑换、消费方调用、适配和分流，不写京豆账本最终规则。 | jd-sep 和中间层都不持有京豆核心账本，越界写账本会污染 PRD。 | “商城直接扣减用户京豆并生成京豆账本流水。” | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jposMiddleware/system_facts/responsibilities.md` |
| 兑换需求必须写新老链路分流条件和兜底。 | 老商城仍有新/老规则和新积分商城协作，漏分流会落错系统。 | “所有兑换订单统一走新版取消逻辑。” | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/capabilities.md` |
| 取消需求必须写库存归还或不归还口径。 | 某些业务组支持取消不退库存，漏写会造成库存错回。 | “用户取消后库存自动归还，积分自动退回。” | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/common-risks.md` |
| 中间层查询必须写积分类型、渠道/规则、订单、用户和商品维度。 | 渠道和规则可按积分类型查询，逆向可退量依赖订单、用户和商品维度。 | “按订单查可退京豆，返回可退数量。” | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` |
| 活动特殊过期配置必须写格式校验和错误提示。 | 特殊过期字段会校验格式，配置错误会被拦截。 | “运营可填写任意过期配置，保存后立即生效。” | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` |
| 迁移/调度需求必须写任务范围、字段映射、重试、比对和异常处理。 | 迁移会写目标流水和账户，字段映射或动态更新范围错误会放大资损/对账风险。 | “跑批修复历史数据，失败后重新跑即可。” | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` |
| 涉及伊藤时必须单独自查，不能沿用通用迁移/兑换口径。 | 伊藤有独立消费豆迁移监听链路。 | “所有业务线按同一迁移规则处理，包括伊藤。” | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` |

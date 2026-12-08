# 11 反馈与复盘

| 日期 | 需求 | 问题类型 | 处理结果 | 是否回写 |
|---|---|---|---|---|
| 2026-08-29 | P5 sep 域包初始化 | 域边界 | 将 sep 限定为积分商城老架构兑换/活动商品/取消/分流、中间层适配和调度迁移；京豆账本最终规则不进入本域；依据 `applications/jd-sep/system_facts/responsibilities.md`、`applications/jposMiddleware/system_facts/responsibilities.md`、`applications/dispatchsvc/system_facts/responsibilities.md`。 | 已回写本域包 |
| 2026-08-29 | P5 sep 域包初始化 | 写作铁律 | 兑换需求强制写新老链路和库存口径，中间层查询强制写积分类型/订单/用户/商品，迁移需求强制写字段映射和比对；依据 `applications/jd-sep/system_facts/business-rules.md`、`applications/jposMiddleware/system_facts/common-risks.md`、`applications/dispatchsvc/system_facts/common-risks.md`。 | 已回写本域包 |
| 2026-08-29 | P5 sep 域包初始化 | 单业务线例外 | 伊藤迁移链路设为 sep 域常驻自查项；依据 `applications/dispatchsvc/system_facts/business-rules.md`、`applications/dispatchsvc/system_facts/common-risks.md`。 | 已回写本域包 |

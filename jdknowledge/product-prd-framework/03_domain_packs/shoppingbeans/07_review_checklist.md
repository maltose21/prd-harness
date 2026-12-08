# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 域边界 | Blocker | PRD 没有把积分商城兑换、京豆账本或 POP 商家京豆计划写进 shoppingbeans。 | `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md` |
| 业务线拆分 | Blocker | Plus、大盘、黔货出山、青绿/酒类、SKU 商业化积分按需求明确适用或排除。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md` |
| 预返/实返 | Blocker | 预返和实返分开；商详、购物车、结算页、支付完成页的口径分开。 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` |
| 黑名单规则 | Blocker | 写清店铺/SKU/站点/场景、Plus/大盘范围、来源、并集、生效、停用、预返和实返影响。 | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md` |
| 台账一致性 | Blocker | 订单返豆、退款返豆、ACF 台账、原订单追溯和财务一致性完整。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 批量与异步 | Major | 文件上传量级、格式、入参校验、异步查询状态、失败提示和重试都写清。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 消息重复处理 | Major | 订单完成和退款消息写明去重、幂等、重复处理入口和异常补偿。 | `applications/admin.shoppingbeans.jd.local/system_facts/events.md` |
| 训练样例对照 | Major | 黑名单对照 #11/#12/#13/#14，主动领取对照 #17，场景屏蔽对照 #19；测试集 PRD 不作为训练对照。 | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/17-PC非PLUS购物返豆主动领取.md`；`docs/training/raw-prds/19-东咚团屏蔽返京豆.md` |

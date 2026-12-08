# 11 反馈与复盘

| 日期 | 需求 | 问题类型 | 处理结果 | 是否回写 |
|---|---|---|---|---|
| 2026-08-29 | P5 shoppingbeans 域包初始化 | 域边界 | 将 shoppingbeans 限定为购物返豆计算、订单/退款台账、ACF 台账、黑名单、商业化积分查询和消息重复处理；积分商城兑换、京豆账本和 POP 商家京豆计划不进入本域；依据 `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`。 | 已回写本域包 |
| 2026-08-29 | P5 shoppingbeans 域包初始化 | 写作铁律 | Plus/大盘/黔货出山强制拆分，预返/实返强制拆分，订单/退款强制写台账；依据 `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`、`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`。 | 已回写本域包 |
| 2026-09-09 | 训练集/测试集隔离修复 | Golden Case | #11/#12/#13/#14 作为黑名单与场景屏蔽主样本，#17 作为主动领取样本；原测试集 PRD 不再作为训练样本。 | 已回写本域包 |

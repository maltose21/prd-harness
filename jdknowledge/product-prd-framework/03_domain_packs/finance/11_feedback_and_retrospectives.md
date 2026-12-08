# 11 反馈与复盘

| 日期 | 需求 | 问题类型 | 处理结果 | 是否回写 |
|---|---|---|---|---|
| 2026-08-29 | P3 finance 域包初始化 | 域边界 | 将兑换订单、豆池预算、触达调度从 finance 拆出，只保留京豆核心账户、抵扣、营销豆、POP 商家京豆、运营规则和缓存同步；依据 `applications/jifen-soa/system_facts/responsibilities.md`、`applications/bean-deduction-rule/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/responsibilities.md`。 | 已回写本域包 |
| 2026-08-29 | P3 finance 域包初始化 | 写作铁律 | 抵扣需求强制写 SKU 和费用项，逆向需求强制写原交易和过期状态；依据 `applications/bean-deduction-rule/system_facts/common-risks.md`、`applications/jifen-soa/system_facts/common-risks.md`、`docs/training/raw-prds/09-SKU维度抵扣.md`、`docs/training/raw-prds/10-逆向退款内容改造.md`。 | 已回写本域包 |
| 2026-08-29 | P3 finance 域包初始化 | 存疑处理 | `asset`、`asset-shop` 源码未到，plus 回滚流水相关规则不写入正文；依据 `docs/PROGRESS.md`。 | 记录阻塞，不回写规则 |

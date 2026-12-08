# 11 反馈与复盘

| 日期 | 需求 | 问题类型 | 处理结果 | 是否回写 |
|---|---|---|---|---|
| 2026-08-29 | P3 mall 域包初始化 | 域边界 | 将新兑换订单、通兑外部接入和积分操作纳入 mall，将普通京豆账本、老后台、库存本体排除；依据 `applications/fin-point-mall/system_facts/responsibilities.md`、`applications/point-shop-sep/system_facts/responsibilities.md`、`applications/point-shop-sep-score/system_facts/responsibilities.md`。 | 已回写本域包 |
| 2026-08-29 | P3 mall 域包初始化 | 写作铁律 | 固化兑换取消必须写混合支付条件、外部接入必须拆查询/发放/交易记录/兑换、积分回滚必须分消费/收入/计划名；依据 `applications/fin-point-mall/system_facts/business-rules.md`、`applications/point-shop-sep/system_facts/business-rules.md`、`applications/point-shop-sep-score/system_facts/business-rules.md`。 | 已回写本域包 |
| 2026-08-29 | P3 mall 域包初始化 | 样例校准 | mall 直接训练样例偏少，使用 #02 外部积分体系接入和 #00 兑换权益边界作为样例，具体规则全部回到 P2 system facts；依据 `docs/training/raw-prds/02-联调需求登记ET.md`、`docs/training/raw-prds/00-京豆大盘规则-0401.txt`。 | 已回写本域包 |

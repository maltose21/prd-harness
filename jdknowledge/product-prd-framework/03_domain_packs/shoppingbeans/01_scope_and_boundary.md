# 01 范围与边界

## 本域管什么

- 订单维度台账、Plus/黔货出山等购物返豆计算、ACF 台账写入和退款返豆处理；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`、`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`。
- SKU 商业化积分异步查询、订单发豆列表查询、手工采集、返利活动规则和文件日志；来源：`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`、`applications/admin.shoppingbeans.jd.local/system_facts/data-model.md`。
- 购物返豆黑名单、Plus 与大盘分开配置、店铺/SKU/站点/场景屏蔽、预返与实返屏蔽口径；来源：`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`、`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`、`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`、`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md`。
- 订单完成和退款消息重复处理、异步计算、台账写入后的京豆/积分发放链路衔接；来源：`applications/admin.shoppingbeans.jd.local/system_facts/events.md`、`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`。

## 本域不管什么

- 不负责积分商城商品兑换、活动商品、兑换取消或库存归还；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`、`applications/jd-sep/system_facts/responsibilities.md`。
- 不作为京豆核心账本，不定义最终余额、发扣退和账本有效期规则；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`。
- 不定义 POP 商家京豆计划，不替代 POP 商家侧账户计划和接口授权；来源：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`。
- 不把卡中台价保、退款、计费样例当购物返豆事实；购物返豆以本域 system_facts 和京豆训练 PRD 为准；来源：`product-prd-framework/PM_AGENT.md`、`docs/PROGRESS.md`。

## 上下游边界

- 上游来自购物返豆订单/退款任务、后台查询和外部 RPC 调用方；下游写 ACF 台账库、调用京豆/积分发放服务并消费订单消息；来源：`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`。
- 订单完成和退款消息有重复处理入口，PRD 不能只写“收到消息即发豆/扣回”，必须写重复处理、台账一致性和失败重试；来源：`applications/admin.shoppingbeans.jd.local/system_facts/events.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- Plus、黔货出山等业务线计算不同，新增返豆规则不能默认复用 Plus 计算；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- Plus 黑名单与大盘黑名单可分开配置，店铺、SKU、站点和场景屏蔽需要分别说明影响预返还是实返；来源：`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`、`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`、`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`。

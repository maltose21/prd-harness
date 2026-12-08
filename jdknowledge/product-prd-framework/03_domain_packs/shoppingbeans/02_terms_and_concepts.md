# 02 术语与概念

| 术语 | 业务解释 | 来源 | 注意事项 |
|---|---|---|---|
| 购物返豆 | 用户购物后按订单、商品、业务线和规则计算返还京豆/积分的能力。 | `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md` | 本域处理返豆计算和台账，不是京豆账本。 |
| 购物预返 | 下单前或支付完成页展示的预计返豆信息。 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` | 需要区分商详/购物车/结算页预返与支付完成页预返。 |
| 购物实返 | 订单完成后实际计算并发放的返豆。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md` | 必须写订单维度追溯和台账。 |
| Plus 返豆 | Plus 会员订单返豆的专门计算逻辑。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` | 不能套用黔货出山或大盘口径。 |
| 大盘返豆 | 非 Plus 或平台大盘购物返豆规则集合。 | `docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`；`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md` | 与 Plus 黑名单和站点白名单存在不同口径。 |
| 返豆黑名单 | 通过店铺、SKU、站点或场景屏蔽购物返豆的规则。 | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` | 要写清作用于 Plus、大盘或两者。 |
| 黑名单范围值 | 黑名单列表中用于表达限制大盘和 Plus 等渠道的范围标识。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md` | PRD 要解释业务含义，避免只写编码。 |
| 风控推送黑名单 | 风控侧推送的店铺黑名单记录。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md` | 风控记录不可通过运营后台停用，人工黑与风控黑取并集。 |
| ACF 台账 | 购物返豆计算后写入的订单/退款台账。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md` | 退款逆向也要写台账，否则财务不一致。 |
| SKU 商业化积分 | 可异步查询的 SKU 维度商业化积分信息。 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md` | 异步查询要写查询状态和失败兜底。 |
| 手工采集任务 | 用于手工采集订单和商品明细的任务对象。 | `applications/admin.shoppingbeans.jd.local/system_facts/data-model.md` | 涉及批量任务时要写明任务状态和明细。 |
| 消息重复处理 | 订单完成、退款完成消息重复进入时的处理入口。 | `applications/admin.shoppingbeans.jd.local/system_facts/events.md` | PRD 要写去重、重试和台账一致性。 |

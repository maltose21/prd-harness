# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| 返豆需求必须先拆 Plus、大盘、黔货出山和其他业务线。 | 不同业务线计算不同，直接复用 Plus 规则会导致返豆错误。 | “购物返豆统一按 Plus 规则计算。” | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 预返和实返必须分开写，支付完成页预返也要单独判断。 | 订单后金额变化会影响订单后的预返和实返，但不必然影响商详/购物车/结算页预返。 | “金额变化后所有前台预返均按新实付金额展示。” | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md` |
| 黑名单必须写清 Plus/大盘范围、来源、预返/实返影响、生效和停用。 | Plus 与大盘支持分别配置，风控和人工黑名单来源不同，停用规则不同。 | “新增返豆黑名单，命中后不返豆。” | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` |
| 订单返豆写入必须写订单台账和 ACF 台账。 | 本域存在订单维度台账和 ACF 台账，漏写会导致发豆不可追溯。 | “订单完成后给用户发放返豆即可。” | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md` |
| 退款逆向必须写退款台账和财务一致性。 | 退款未同步台账会导致返豆与财务不一致。 | “退款后扣回返豆，无需其他处理。” | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 批量上传和批量查询必须写数量、格式、入参校验和失败提示。 | 店铺黑名单有单次上传量级要求，订单发豆列表查询也有参数校验。 | “支持批量上传/批量查询，失败提示后重试。” | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 订单完成和退款消息必须写重复处理、幂等和重试。 | 系统存在订单完成和退款 MQ 重复处理入口，直接发豆/扣回会重复入账。 | “收到订单完成消息后立即发豆。” | `applications/admin.shoppingbeans.jd.local/system_facts/events.md` |
| 站点/场景屏蔽必须写与白名单、黑名单同时命中的优先级。 | 大盘返豆场景屏蔽和站点白名单会同时命中，优先级不清会造成增发或误屏蔽。 | “命中站点白名单就返豆，命中场景黑名单就不返。” | `docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`；`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md` |

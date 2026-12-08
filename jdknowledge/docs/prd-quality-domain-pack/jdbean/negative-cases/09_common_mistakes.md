# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 把 Plus 返豆和大盘返豆写成同一套黑名单。 | Plus 与大盘屏蔽范围不同，会误屏蔽或增发。 | PRD 只有“返豆黑名单”，没有 Plus/大盘范围。 | 按 Plus、大盘、两者同时作用三类写范围和结果。 | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` |
| 只屏蔽实返，漏写预返。 | 前台仍展示可返豆，用户预期与最终发放不一致。 | PRD 写“实返不发”，没有商详/购物车/结算页/支付完成页展示口径。 | 分预返和实返写命中黑名单后的展示与发放结果。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md` |
| 将 Plus 计算套到黔货出山等业务线。 | 业务线计算差异被抹平，导致返豆金额错误。 | PRD 写“所有购物返豆按 Plus 倍率/规则”。 | 先拆业务线，再分别写计算、台账和验收。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 退款只写扣回，不写退款台账和 ACF 台账。 | 返豆和财务不一致，后续无法对账。 | PRD 没有退款台账、ACF 台账或原订单追溯。 | 补退款台账、ACF 台账、原订单关联和重复消息处理。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 订单后金额变化仍按原实付金额返豆。 | 实际支付减少后若仍按原金额计算，返豆可能多发或错误展示。 | PRD 没有“支付链路金额变化后的实付金额”口径。 | 支付完成页预返和实返需重新确认实付金额口径。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md` |
| 风控黑和人工黑停用规则混写。 | 运营可能误停风控黑，或人工黑停用后错误恢复。 | PRD 只写“支持停用黑名单”，没有来源限制。 | 风控黑不可后台停用，人工黑可停用但不可恢复，只能重新添加。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md` |
| 批量查询或上传没有数量、格式和入参校验。 | 大批量请求拖垮查询或上传失败不可定位。 | PRD 只写“批量上传/查询”，没有模板、数量、格式和失败提示。 | 写单次量级、文件格式、模板、查询参数和失败提示。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 消息重复处理缺失。 | 订单完成或退款消息重复会造成重复发放、重复扣回或台账重复。 | PRD 只有“收到消息处理”，没有去重/幂等。 | 增加重复消息入口、幂等键、重试和台账一致性校验。 | `applications/admin.shoppingbeans.jd.local/system_facts/events.md` |
| POP 改价后返豆漏扣 236-调价优惠资产。 | 商家改价（只降不升）后仍按原实付金额返豆，会多返京豆/积分，造成资损。 | PRD 涉及 POP 改价但没有“实付金额扣减 236-调价优惠（负向资产）”口径。 | 返豆实付金额扣减 236-调价资产（拆到商品行）；分预返/实返：支付完成页预返扣、订单前预返不扣；写 OCS 取不到调价数据时的降级策略。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`（R029-R032）；`docs/eval/PRD20-claim-ledger-sample.md` |
| POP 改价返豆漏写跨业务线影响。 | 只写大盘返豆扣减，漏 PLUS/青绿/酒类积分，各线口径不一致。 | PRD 只写“购物返豆扣 236”，没说 PLUS 用大盘基础值、青绿/酒类默认扣减。 | 分业务线写：PLUS 侧用大盘基础值不改造、青绿/酒类积分默认扣减调价资产、茅台扩展 POP 时默认扣。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`（R031）；`docs/eval/PRD20-claim-ledger-sample.md`（C003/C004/C006） |
| 返豆屏蔽（币种/黑名单/场景等）做业务线拆分时漏线。 | 屏蔽只写了大盘/PLUS，漏黔货出山或购物送豆，命中屏蔽时这些线照发，口径不一致。 | PRD 屏蔽范围表只列大盘/PLUS/多倍返，没有黔货出山、购物送豆。 | 拆全返豆线：大盘/PLUS/多倍返（京豆）+ 黔货出山 + 青绿/酒类（积分）；购物送豆是否纳入需 PM 确认（易漏，PRD-2026-009 PM 补“待确认--暂不处理”）。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`（R002 黔货出山独立计算）；`docs/prd/PRD-2026-009-multicurrency-rebate-shield/PRD.md` |

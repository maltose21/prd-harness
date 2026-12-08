# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 树 1：返豆场景先判业务线 | 需求影响 Plus、大盘、黔货出山、青绿/酒类积分，还是 SKU 商业化积分查询？ | Plus → 写专门计算/黑名单；大盘 → 写站点/场景规则；黔货出山 → 单独计算；商业化积分 → 异步查询。 | PRD 第一层拆业务线和订单场景，避免一个返豆规则覆盖所有业务。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 树 1：[需用训练集样本验证] | 订单后金额变化会影响购物实返和支付完成页预返的实付金额口径。 | 支付链路金额变化 → 确认是否按变化后的实付金额计算返豆；商详/购物车/结算页预返 → 不直接套用订单后金额口径。 | 输出预返/实返分层、实付金额口径、业务线影响告知和默认口径。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md` |
| 树 2：黑名单先判 Plus 和大盘 | 黑名单影响 Plus、大盘，还是两者同时影响？ | Plus 黑 → 只限制 Plus；大盘黑 → 只限制大盘；两者黑 → 预返/实返都要写；来源不同 → 写并集和停用限制。 | PRD 必须写范围、来源、预返/实返、列表字段、操作人和生效/停用状态。 | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md` |
| 树 2：走通样本 #12 | Plus 店铺黑名单要求独立菜单、批量上传、数量上限、操作人、风控/人工并集、停用限制、预返和实返都屏蔽。 | 运营人工黑 → 可停用但不可恢复；风控推送黑 → 后台不可停用；重复 shop → 提交失败。 | 输出新增弹窗、列表搜索、文件校验、状态、来源、操作人和生效时间。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md` |
| 树 3：站点/场景屏蔽如何与白名单叠加 | 需求按站点、场景识别或订单渠道屏蔽大盘返豆吗？ | 命中场景黑 → 不返；命中站点白 → 返；同时命中 → 写优先级、监控对比和异常确认。 | PRD 输出站点表、场景识别、白名单、切量/监控和异常确认机制。 | `docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`；`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md`；`docs/training/raw-prds/19-东咚团屏蔽返京豆.md` |
| 树 4：逆向/退款是否影响台账 | 需求是否涉及退款、重复消息、订单发豆列表或台账回查？ | 涉及退款 → 写退款台账和 ACF；涉及重复消息 → 写去重/幂等；只查询 → 写入参校验和展示字段。 | 避免只写发豆结果，不写财务台账和重复处理。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`；`applications/admin.shoppingbeans.jd.local/system_facts/events.md` |
| 树 5：改价/调价是否影响返豆实付金额 | 需求是否涉及 POP 商家改价、调价资产、实付金额口径变化？ | 涉及改价 → 返豆实付金额必须扣减 236-调价优惠（负向资产，拆到商品行，见 R029/R031）；分预返/实返 → 支付完成页预返扣减、订单前预返（商详/购物车/结算页）不扣（R032）；PLUS 侧 → 用大盘基础值不改造；青绿/酒类 → 默认扣减。 | 输出：236 调价资产扣减口径、预返/实返分层、OCS 取不到数据的降级策略、跨业务线（PLUS/青绿/酒类）影响。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`（R029-R032）；`docs/eval/PRD20-claim-ledger-sample.md` |

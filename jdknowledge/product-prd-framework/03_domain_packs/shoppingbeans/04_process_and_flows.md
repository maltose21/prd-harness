# 04 流程与链路

## 正向流程

- 购物实返：订单完成任务触发 → 按业务线计算 Plus、黔货出山或其他购物返豆 → 保存订单维度发豆台账 → 写 ACF 台账 → 调用京豆/积分发放链路；来源：`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`、`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`。
- 购物预返：商详、购物车、结算页或支付完成页展示预计返豆 → 按用户类型、订单场景、黑名单和实付金额判断展示值 → 命中屏蔽时不展示或提示不可返；来源：`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`、`docs/training/raw-prds/17-PC非PLUS购物返豆主动领取.md`、`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`。
- 黑名单配置：运营或风控提供店铺/SKU/站点/场景屏蔽信息 → 校验文件、数量、操作人、来源和生效时间 → 形成 Plus、大盘或两者的屏蔽结果 → 同时影响预返和实返；来源：`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`、`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`、`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`。
- 商业化积分查询：外部调用方发起 SKU 商业化积分异步查询或订单发豆列表查询 → 系统校验入参 → 返回异步结果或订单列表；来源：`applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。

## 逆向流程

- 退款返豆：退款任务触发 → 写退款返豆相关台账和 ACF 台账 → 与原订单返豆台账保持一致 → 必要时调用京豆/积分发放链路处理逆向结果；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- 订单后金额变化：订单支付链路中发生金额变化时，支付完成页预返和实返需重新确认实付金额口径 → 可能导致不返或返豆减少；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`。
- 黑名单停用：运营人工黑名单可在截止前停用，停用后不能恢复，只能重新添加；风控推送黑名单不能通过运营后台停用；来源：`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`。
- 主动领取：非 Plus 用户在订单完成后进入主动领取流程，是否为 Plus 以订单完成时用户身份判断；来源：`docs/training/raw-prds/17-PC非PLUS购物返豆主动领取.md`。

## 异常与补偿

- 退款逆向必须同步台账，否则返豆与财务不一致；来源：`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- 订单发豆列表批量查询有入参校验，批量需求要控制查询范围和失败提示；来源：`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- Plus 和黔货出山计算不同，不能把 Plus 规则套到其他业务线；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。
- 订单完成和退款 MQ 有重复处理入口，PRD 要写去重、重试、台账幂等和异常补偿；来源：`applications/admin.shoppingbeans.jd.local/system_facts/events.md`。
- 大盘站点屏蔽、站点白名单和场景屏蔽同时命中时，PRD 必须写优先级和监控对比；来源：`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md`、`docs/training/raw-prds/14-大盘返豆场景屏蔽新.md`。

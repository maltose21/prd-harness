# 03 域内需求分类

| 分类 | 判断条件 | 生成重点 | 常见漏项 | 来源 |
|---|---|---|---|---|
| 决策类 | 需要判断订单是否返豆、Plus/大盘是否屏蔽、站点/场景是否加白、店铺/SKU 是否命中黑名单、用户是否需要主动领取。 | 写清用户类型、业务线、订单场景、店铺/SKU、站点、场景识别、黑白名单优先级和命中后结果。 | Plus 与大盘混写；只写黑名单命中，不写预返/实返；漏站点白名单和场景屏蔽优先级。 | `product-prd-framework/02_requirement_taxonomy/requirement_types.md`；`docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md`；`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`docs/training/raw-prds/13-大盘返豆场景屏蔽旧.md` |
| 状态流转类 | 涉及黑名单启用/停用/到期、订单完成消息、退款消息、手工采集任务、异步查询或主动领取状态。 | 写清生效时间、截止时间、停用后结果、消息重复处理、查询中/成功/失败和退款台账状态。 | 把黑名单停用写成可恢复；把异步查询写成同步返回；漏退款消息重复处理。 | `docs/training/raw-prds/12-PLUS返豆店铺加黑.md`；`applications/admin.shoppingbeans.jd.local/system_facts/events.md`；`applications/admin.shoppingbeans.jd.local/system_facts/data-model.md` |
| 消费写类 | 会计算返豆、写订单台账、写 ACF 台账、写退款台账、上传黑名单文件、维护返利活动或手工采集任务。 | 写清订单维度、商品维度、业务线、实付金额、台账字段、操作人、文件校验、幂等、重复消息和对账。 | 只写“发放京豆”，漏订单台账/ACF 台账；漏订单后金额变化口径；漏操作人和文件校验。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md` |
| 展示聚合类 | 查询订单发豆列表、SKU 商业化积分、黑名单列表、返利活动文件日志、主动领取入口或后台列表。 | 写清查询条件、字段、分页、状态、操作人、来源、异步结果、空态和失败提示。 | 批量查询不控入参；黑名单列表不写来源和状态；PC 主动领取只写入口不写会员判断。 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md`；`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`；`docs/training/raw-prds/17-PC非PLUS购物返豆主动领取.md` |

## 域内叠加规则

- 黑名单需求通常是“决策类 + 状态流转类 + 消费写类 + 展示聚合类”：先判 Plus/大盘和命中优先级，再写上传/停用、生效状态、列表字段和预返/实返影响；来源：`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`。
- 返豆计算需求通常是“决策类 + 消费写类”：先判业务线和订单场景，再写实付金额、商品维度、订单台账和 ACF 台账；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`。
- 退款/逆向需求通常是“状态流转类 + 消费写类”：先写退款消息和重复处理，再写退款台账与财务一致性；来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md`、`applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md`。

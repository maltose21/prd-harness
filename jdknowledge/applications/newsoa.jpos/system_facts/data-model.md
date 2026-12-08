# newsoa.jpos data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- JPeasEntity：发扣退请求对象。
- MarketingExpiresResponseDTO/MarketingExpiresDetailDTO：过期营销豆响应和明细。
- PointsExpireQueryRequestDTO：过期查询请求。

## 状态/枚举

- [E001]OrderStatus/[E002]OrderSource/[E003]OrderRelation：订单相关状态 (last_verified:2026-11-02)。
- [E004]ExchangeJpeasStatus：兑换京豆状态 (last_verified:2026-11-02)。

## [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-06数据事实：activity_cost_belong.fourth_dept_id为四级成本核心字段，下游bdm_jdr_sch_jpos_activity_cost_belong需同步消费。
- TRD-2025-Q2-27数据事实：activity_rules_items的arid、itype、strings是规则项唯一维度，重复pin不能生成同维度多行。
- TRD-2025-Q2-27数据事实：repeatPinDetailList保存每个重复pin对应的businessBill1、businessBill2、perNum，供worker逐条执行。
- TRD-2026-H1-17数据事实：科技主体由DUCC配置承载，PRD需写配置key、默认值和非法配置影响。
- TRD-2026-H1-15数据事实：配置简化不新增DDL，库存相关状态变化主要落在既有活动、活动商品和库存缓存模型。

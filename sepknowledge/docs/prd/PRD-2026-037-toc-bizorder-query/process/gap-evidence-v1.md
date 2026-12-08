# gap 证据链 — PRD-2026-037-toc-bizorder-query

> 原始 codegraph/代码证据（类名/file:line/枚举全量清单），供 extract-reviewer 阶段2 查证。
> extract 正文只放业务语言翻译 + 证据编号，不出现类名/接口名/表名。

## GE-1-1 底层「按业务订单id查兑换单」能力存在且仅在用（成立性1）

- 需求点：增加 to c 接口，业务订单 id 查兑换信息
- 原始证据：
  - `fin-pointmall-domain/.../repository/ExchangeOrderRepository.java:265` 声明 `ExchangeOrderBO queryExchangeByBusinessOrderId(String businessOrderId, String userPin)`
  - `fin-pointmall-infra-impl/.../repository/impl/ExchangeOrderRepositoryImpl.java:1017-1025` 实现：先判 userPin/businessOrderId 非空，取路由分片，调 mapper
  - `fin-pointmall-infra-impl/.../mapper/FinExchangeOrderMapper.xml:592-597` SQL：`SELECT ... FROM fin_exchange_order WHERE user_pin = #{userPin} AND business_order_id = #{businessOrderId}`
  - 调用方（6 处，全部 MQ 内部消费）：
    - `OrderRefundGatewayImpl.java:88`
    - `OrderReconciliationGatewayImpl.java:59`
    - `OrderCompleteGatewayImpl.java:48`
    - `OrderCancelGatewayImpl.java:84`
    - `OrderSelfMarketOutStorageGatewayImpl.java:50`
    - `OrderPopOutStorageGatewayImpl.java:47`
- 业务翻译：新链路（fin-point-mall）已有「凭用户 + 业务订单号查兑换单」的数据能力，但只被 ERP 订单消息处理内部调用，从未对外暴露。
- 覆盖判断：底层数据能力完全覆盖（新链路兑换单）。

## GE-1-2 现有对外查询接口入参穷举（成立性1/2，入口穷举表）

需求点：业务订单 id 能否直接调现有对外接口查询兑换信息

| 入口（业务能力名） | 入参约束 | 是否含业务订单id | 粒度 | 覆盖对象 | 来源 |
|---|---|---|---|---|---|
| fin-point-mall 兑换单详情查询（C 端 JSF） | uuid/businessType/userPin/exchangeId/oldExchangeId/jdOrderClient/jdOrderIp | 否 | 单条 | 新链路兑换单 | QueryExchangeOrderApiParam.java |
| fin-point-mall 兑换单列表查询（C 端 JSF） | userPin/userType/status/分页/商品类型/时间窗/业务组/businessType | 否 | 分页列表 | 新链路兑换单 | QueryExchangeOrderListApiParam.java |
| fin-point-mall shop 端兑换单详情（商家后台 JSF） | QueryExchangeOrderDetailApiParam（含 exchangeOrderId/oldExchangeOrderId/userPin/shopId） | 否 | 单条 | 新链路兑换单（商家维度，带水平越权校验） | QueryExchangeDetailParam.java / shop ExchangeOrderQueryApi |
| jd-sep C 端兑换详情（/color/exchangeQuery/order/detail） | body 解析 businessType + exchangeId + userPin | 否 | 单条 | 老链路入口（反向查新链路兑换单） | ExchangeInfoQueryController.java |
| jd-sep C 端兑换详情（byUuid，/order/detailByUuid） | businessGroup + outerBusinessType + uuid + userPin | 否 | 单条 | 外部渠道 | ExchangeQueryController.java:getExchangeDetailByUuid |

- 结论：现有 5 个对外查询入口，**无一**支持「仅凭业务订单 id + 用户」入参。入参要么是兑换单 id（exchangeId），要么是 uuid。业务订单 id 仅存在于底层内部方法，未上升到任何对外接口入参。
- 覆盖判断：对外接口层不覆盖「业务订单 id 入参」这一诉求，存在对外接口缺口；底层数据能力已覆盖。

## GE-1-3 兑换单→业务订单id 的承载语义（同一字段多写入者核查）

需求点：业务订单 id 是什么、由谁写入、含义是否唯一

- 原始证据（businessOrderId 统一回填点 + 9 类权益 handler 写入情况）：
  - 统一回填点：`SendRightsActionImpl.java:65` `exchangeOrderBO.setBusinessOrderId(sendRightsResult.getData().getBusinessOrderId())` —— 发放权益成功时，从发放结果取 businessOrderId 写回兑换单
  - 9 类权益 handler 是否回填（grep 各 handler BusinessOrderId 出现次数 + setBusinessOrderId 调用点）：
    - ERP 实物：`ERPOrderHandlerImpl.java:298` `String businessOrderId = String.valueOf(erpOrder.getOrderId())` → ERP 单号（回填 ✅）
    - 普通优惠券：`CouponHandlerImpl.java` 11 处 → 券号（✅）
    - PLUS 券包：`CouponPackageHandlerImpl.java:293` 注释「plus券包 businessOrderId 使用兑换单id」→ 兑换单号兜底（✅）
    - 科技券/白条券：`PayCouponHandlerImpl.java:102-105` 对含 `_` 的 businessOrderId 做 split → 券号（✅）
    - PLUS 异业：`PlusCooperatorHandlerImpl.java:171` → 异业订单号（✅）
    - 京东读书 VIP：`JdReadRightsHandlerImpl.java:120/255` → 读书订单号（✅）
    - 京东寄件：`JdExpressHandlerImpl.java` BusinessOrderId 出现 0 次 → **不回填**（❌）
    - 健康问诊：`JdHealthHandlerImpl.java` BusinessOrderId 出现 0 次 → **不回填**（❌）
    - 爱康体检：`HealthCheckRightsHandlerImpl.java:59` 写回逻辑被注释 `//sendRightsResult.setBusinessOrderId(...)` → **不回填**（❌）
- 业务翻译：业务订单 id 是兑换单通用字段，多数商品类型回填、值随商品类型不同（ERP 单号/券号/兑换单号/异业单号/读书单号）；但京东寄件、健康问诊、爱康体检三类不回填，兑换单的 businessOrderId 为空。
- 覆盖判断：凭业务订单 id 查兑换信息，**查不到寄件/问诊/体检三类权益的兑换单**；其余商品类型可查但口径不唯一，需研发联调对齐。PRD 侧只写「凭业务订单 id 查对应的兑换信息」，覆盖范围标注三类不回填权益。

## 职责边界核查（product-scope 过滤）

- product-scope「做什么」含「承载积分兑换的全流程」，兑换单查询属本方职责。
- product-scope「不做什么」：不管理积分本身、不做支付、不做物流、不做采购——本需求不触碰这些边界。
- 结论：不越界，属积分商城域内需求。

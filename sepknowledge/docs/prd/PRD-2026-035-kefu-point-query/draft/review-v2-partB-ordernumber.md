# 独立裁决 — 下游订单号的真实决定因素（Review v2 / B 项）
> 独立上下文，只读审核。日期：2026-11-24

## 裁决结论（先给结论）
**不由权益类型决定，也不是"某一个字段有没有值"，而是由「走哪条下单链路」决定；链路还决定了订单号落在哪个字段。** 兑换单上有两个独立的订单号列（`erp_order_id`、`business_order_id`，`ExchangeMapper.xml:30/75`）。`erp_order_id` 只被三个下单任务回写；而**京东商品（SKU）走京东内单时，真订单号写进的是 `business_order_id`，不是 `erp_order_id`**（`ExchangeCreateOrderExtStandardHorzService.java:233`）。`business_order_id` 是个"下游回执ID"通用槽位，几乎所有权益类型都往里写，但写进去的东西按类型不同可能是订单号、券ID、兑换单自己的ID或外部业务ID。所以"有值就展示成下游订单号"会直接把券ID当订单号给客服看。

## 第 2 版那句附带断言的裁决
| 断言 | 裁决 | 依据 |
|---|---|---|
| 该字段只在三类下单任务回写（京东自营实物 / 权益中心 / 权益中心虚拟品卡） | **成立，但只对 `erp_order_id` 成立** | 全仓仅 3 处写入：`SubmitVopOrderHandler.java:140`（VOP_PRODUCT=3 京东自营实物）、`SubmitRightsOrderHandler.java:137`（RIGHTS_PRODUCT=7）、`SubmitRightsVirtualOrderHandler.java:149`（RIGHTS_VIRTUAL_CARD=8）；类型↔任务绑定见 `ExchangeWareTypeEnum.java:27/34/36`。`DealExchangeResultHandler.java:93` 只是原值回带，不新增 |
| **京东商品现状没有下游 ERP 订单号** | **不成立** | `ExchangeCreateOrderExtStandardHorzService.java:140` 条件为 `isSku(wareType) && isSupportErpOrder(orderType)` → 走主站通用下单；成功后 `:233` `exchange.setBusinessOrderId(String.valueOf(erpOrder.getOrderId()))`，并经 `ExchangeManagerImpl.java:650` 落库。京东商品**有**下游 ERP 订单号，只是存在另一个列里 |
| 商羚实物、积理商品现状没有 | **成立** | `ExchangeWareTypeEnum.java:226` `isSku()` 只认 `SKU(1)`，SELLING_SKU(10)、JILI_SKU(19)（`:38/:50`）进不了 ERP 下单分支；两类也无 `erp_order_id`/ERP 回写点 |
| 按"字段有无值"展示、不按权益类型推断 | **部分成立** | 方向对（别用类型硬推），但缺了"哪个字段"和"字段里是什么"。只说"有值就展示"会误展示券ID等非订单号，见下文"券类的陷阱" |

## 订单号类字段清单
| 字段（业务语言） | 谁写入 | 写的是什么 | file:line |
|---|---|---|---|
| ERP 订单号 `erp_order_id`（Long） | VOP 下单任务 | 京东 VOP 返回的京东订单号 `result.getJdOrderId()` | `jd-sep-service/.../handler/SubmitVopOrderHandler.java:140` |
| 同上 | 权益中心下单任务 | 权益中心 `result.getOrderId()` | `jd-sep-service/.../handler/SubmitRightsOrderHandler.java:137` |
| 同上 | 权益虚拟品卡下单任务 | 权益中心 `result.getOrderId()` | `jd-sep-service/.../handler/SubmitRightsVirtualOrderHandler.java:149` |
| 业务单号 `business_order_id`（String） | 京东内单（SKU+ERP） | **主站 ERP 订单号裸值，无类型前缀** | `jd-sep-paas-horz/.../standard/exchange/createorder/ExchangeCreateOrderExtStandardHorzService.java:233`；落库 `jd-sep-manager/.../ExchangeManagerImpl.java:650` |
| 同上 | 通用生产商品回执（标准链路兜底） | 各 `ExchangeWareResponse.businessOrderId` 原样落入 | `jd-sep-paas-core/.../ExchangeWareStandardServiceImpl.java:400` |
| 同上 | CMC 发券 | `2.{couponType}_{券ID}` | `jd-sep-service/.../third/impl/CmcCouponServiceImpl.java:276-281` |
| 同上 | 科技券（支付券） | `28_{prizeInstanceId}` | `jd-sep-service/.../third/impl/PayCouponServiceImpl.java:330` |
| 同上 | 积分收入/消费及其回滚 | **调用方传的外部业务ID** `externalBusinessId` | `jd-sep-web-soa/.../api/score/ScoreOperateConsumeHandler.java:137`、`ScoreOperateIncomeHandler.java:136`、`ScoreOperateConsumeRollBackHandler.java:129`、`ScoreOperateIncomeRollBackHandler.java:125` |
| 同上（新架构 fin-point-mall） | PLUS 券包 | **兑换单自己的 ID** | `fin-pointmall-domain/.../rights/handler/impl/CouponPackageHandlerImpl.java:295` |
| 同上（新架构 fin-point-mall） | 京东内单 ERP | 主站 ERP 订单号 | `fin-pointmall-domain/.../rights/handler/impl/ERPOrderHandlerImpl.java:297-301`；补偿反查回填 `:156` |
| 支付商户单号 `pay_merchant_order_id` | 收银台下单 | `createPayOrderParam.getTradeNum()`，**支付单号不是商品订单号** | `ExchangeCreateOrderExtStandardHorzService.java:406`、`jd-sep-service/.../exchange/impl/ExchangeServiceImpl.java:244` |

补充（影响"字段有无值"规则的可行性）：新架构自有表 `fin_exchange_order` **根本没有 `erp_order_id` 列**，只有 `business_order_id`（`fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/FinExchangeOrderMapper.xml:34/74`）；`erp_order_id` 仅出现在读老表的 `sepmapper/ExchangeMapper.xml:29/107`。另外对外详情接口 `QueryExchangeDetailHandler.java:295` 只回传 `businessOrderId`，**全文无 `erpOrderId`**；客服后台走的 shop 侧 DTO 两个字段都带（`jd-sep-shop-api/.../dto/ExchangeDto.java:137/223`）。

## 下单类型的影响
`OrderTypeEnum`：`ERP(1,"京东ERP订单")`、`SEP(2,"积分商城内部订单")`、`ERP_SEP(3,"京东内单和外单均支持(实际产品不允许)")`（`jd-sep-domain/.../enums/OrderTypeEnum.java:16/20/25`），判定入口 `isSupportErpOrder()` 只认 `ERP(1)`（`:45`）。`OrderSubTypeEnum` 为 `Pop/Self/All`（`OrderSubTypeEnum.java:16/21/26`），只区分自营/POP，与有无订单号无关。
**SKU 类能走 ERP 下单，这是关键**：`ExchangeCreateOrderExtStandardHorzService.java:140` 的条件是 `ExchangeWareTypeEnum.isSku(exchange.getExchangeWareType()) && OrderTypeEnum.isSupportErpOrder(exchange.getOrderType())`。即同一个"京东商品"类型，`orderType=ERP(1)` 时有 ERP 订单号（落 `business_order_id`），`orderType=SEP(2)` 时没有。**所以单看权益类型永远推不出有没有订单号**，必须结合 `order_type`。`fin-point-mall` 两个枚举取值与语义完全一致（`fin-pointmall-common/.../enums/OrderTypeEnum.java:13/17/22`、`OrderSubTypeEnum.java:16/21/26`）。

## 券类的陷阱
券类往 `business_order_id` 里放的是**券ID，不是订单号**，而且带类型前缀。构造函数 `SepCommonUtil.buildBusinessOrderId()`：券类拼成 `wareType + "." + couponType + "_" + 券ID`，其余类型拼成 `wareType_值`（`jd-sep-domain/src/main/java/com/jd/sep/domain/util/SepCommonUtil.java:39-45`）。CMC 发券传入的第一个参数是 `couponInfo.getCouponId()`（`CmcCouponServiceImpl.java:271-276`），科技券传入的是奖品实例ID（`PayCouponServiceImpl.java:330`，取消时又用 `getOrderIdFromBusinessOrderId()` 反解成 `prizeInstanceId`，`:344`）。
三重风险：(1) 券类有值但不是订单号；(2) 券类的值带 `2.x_` 前缀，京东内单的值是裸数字，**两者格式不统一**，客服无法凭格式分辨；(3) 反解工具 `getOrderIdFromBusinessOrderId()`（`SepCommonUtil.java:20`）取下划线后第二段，对无前缀的京东内单订单号会直接返回 `null`。按"有值就当订单号展示"必然把券ID、PLUS券包的兑换单ID、积分接口的外部业务ID都误标成"下游订单号"。

## PRD 该怎么写（给具体修复动作）
1. **删掉"京东商品等现状没有下游 ERP 订单号"这句断言**——事实错误，京东商品 `orderType=ERP` 时有，证据 `ExchangeCreateOrderExtStandardHorzService.java:140/233`。
2. **把"一个下游订单号"拆成两个来源字段**：`erp_order_id`（VOP/权益中心/权益虚拟品卡）与 `business_order_id`（其余全部，含京东内单）。PRD 必须点名客服页面读的是哪个、两个都有值时的优先级。注意对外详情接口当前根本不返回 `erpOrderId`（`QueryExchangeDetailHandler.java:295`）。
3. **`business_order_id` 不能无条件当订单号展示**，必须先按 `exchange_ware_type` 判定语义：SKU+orderType=ERP → 下游订单号；COUPON/JD_PAY_COUPON → 券号/权益凭证号（改标签，别叫订单号）；PLUS券包 → 兑换单号；积分收入/消费 → 外部业务号。
4. **展示规则写成"链路 + 字段"两级**：先由 `exchange_ware_type` + `order_type` 判定该单是否存在下游订单，再取对应字段的值；取不到才显"-"。不要只写"有值就展示"。
5. **明确前缀剥离规则**：券类值形如 `2.{couponType}_{券ID}`，展示前需去前缀；京东内单是裸值不可剥离，否则按 `SepCommonUtil.java:20` 的逻辑会得到 `null`。
6. **补一句字段可用性约束**：新表 `fin_exchange_order` 无 `erp_order_id` 列，新架构单据的下游订单号一律在 `business_order_id`，PRD 若要求展示 `erp_order_id` 需说明仅对老表单据生效。
7. **不要把 `pay_merchant_order_id` 混进来**，那是支付商户单号（`ExchangeCreateOrderExtStandardHorzService.java:406`），与下游商品订单号无关。

## 我的取证边界
**查了**：`jd-sep` 与 `fin-point-mall` 全仓 `setErpOrderId` / `setBusinessOrderId` 写入点（排除 test）；`ExchangeMapper.xml` 与 `FinExchangeOrderMapper.xml` 的订单号类列；两仓 `OrderTypeEnum` / `OrderSubTypeEnum` 全文；`ExchangeWareTypeEnum` 全部取值与 `isSku()`；`SepCommonUtil.buildBusinessOrderId` / `getOrderIdFromBusinessOrderId`；`CmcCouponServiceImpl` / `PayCouponServiceImpl` 的券类写入；`setPayMerchantOrderId` 写入点；shop 侧与 api 侧详情 handler 的字段映射及 `ExchangeDto` / `ExchangeDetail` 字段声明。
**没查**：前端代码（客服后台页面实际渲染哪个字段、字段标签文案未取证）；数据库线上真实数据分布（哪类单据实际有值的比例未取证）；`erp_order_id` 的历史刷数/补偿脚本；VOP、权益中心、主站通用下单的下游服务内部实现；`ExchangeWareStandardServiceImpl.java:400` 之外各 `third/impl` 生产实现是否还有未被 `setBusinessOrderId` 直接命中的回执路径（逐个权益类型的生产实现未穷举）。

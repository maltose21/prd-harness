# 积分商城 — 业务规则库（代码验证）

> 来源：从代码中提取并验证的业务规则。每条标注代码来源。
> 更新：代码变更时重新验证。最后更新：2026-06-09 [from:代码]
> 注：过程指导（入参出参举例、功能点拆分、业务语言边界）见 → `common/knowledge/business-language-guide.md`

## 兑换规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R001 | 兑换请求必须幂等——相同requestId重复请求返回已有兑换单，不重复创建 | [from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange | ✅ 代码验证 |
| R002 | 兑换提交采用Saga状态机：创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果，任一步失败自动回滚 | [from:fin-point-mall代码] SagaStateMachineFactory.buildSubmitSagaStateMachine | ✅ 代码验证 |
| R003 | 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚限购次数→回滚库存→更新为已取消 | [from:fin-point-mall代码] SagaStateMachineFactory.buildCancelSagaStateMachine | ✅ 代码验证 |
| R004 | 兑换前执行责任链校验（CheckChainFactory），包括幂等校验、活动校验、库存校验、限制校验等 | [from:fin-point-mall代码] ExchangeOrderCheckChainFactory | ✅ 代码验证 |

## 商品取消规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R010 | SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELLING_SKU)、伊藤商品(GIFT)、积理商品(JILI_SKU) 可取消 | [from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange=CAN_CANCEL | ✅ 代码验证 |
| R011 | 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包 等不可取消 | [from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange=CANNOT_CANCEL | ✅ 代码验证 |
| R012 | 京东寄件(EXPRESS)、京东健康(ASK_DOCTOR)、京东读书(READ_BOOK)、体检(HEALTH_CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消 | [from:fin-point-mall代码] canCancelExchange=CANNOT_CANCEL_ONLY_SUCCESS | ✅ 代码验证 |

## 支付规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R020 | 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金SCORE_AND_MONEY) | [from:fin-point-mall代码] PayTypeEnum | ✅ 代码验证 |
| R021 | ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍算成功，用户可到详情页重新发起支付 | [from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange | ✅ 代码验证 |
| R022 | 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等 | [from:fin-point-mall代码] UUIDCreator.create() | ✅ 代码验证 |

## 订单状态规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R030 | 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9) | [from:fin-point-mall代码] ExchangeOrderStatus | ✅ 代码验证 |
| R031 | 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE_FAILED(3)变为HAS_ROLL_BACK(4) | [from:fin-point-mall代码] ExchangeOrderStatus | ✅ 代码验证 |

## 活动规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R040 | 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成对客户端均显示为"未终止" | [from:fin-point-mall代码] ActivityStatusEnum | ✅ 代码验证 |
| R041 | 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(NOT_ACTIVITY)已废弃 | [from:fin-point-mall代码] ExchangeTypeEnum @Deprecated | ✅ 代码验证 |

## 配送规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R050 | 4种配送方式：快递(1)、自提(2)、系统发放(3)、供应商履约(4) | [from:fin-point-mall代码] DeliveryModeEnum | ✅ 代码验证 |
| R051 | 仅快递配送方式需要收货地址 | [from:fin-point-mall代码] DeliveryModeEnum.needAddress | ✅ 代码验证 |

## 订单类型规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R060 | 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理 | [from:fin-point-mall代码] OrderTypeEnum | ✅ 代码验证 |
| R061 | ERP_SEP混合模式(3)存在但产品不允许使用 | [from:fin-point-mall代码] OrderTypeEnum 注释"实际产品不允许" | ✅ 代码验证 |

## 兑换提交失败处理

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R070 | 兑换提交失败时触发自动下架监控：记录错误码、店铺ID、wareId、商品类型、用户PIN、wareBusinessId | [from:fin-point-mall代码] dontMonitorWareAutoDown | ✅ 代码验证 |

## 商品属性规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R080 | 仅VOP商品需要初始化token（SKU的needInitToken=0） | [from:fin-point-mall代码] ExchangeWareTypeEnum.needInitToken | ✅ 代码验证 |
| R081 | 仅SKU和VOP商品需要搜索品牌名称 | [from:fin-point-mall代码] needSearchBrandName | ✅ 代码验证 |
| R082 | 仅优惠券和权益虚拟品卡需要扩展字段 | [from:fin-point-mall代码] needExt | ✅ 代码验证 |
| R083 | 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预占库存 | [from:fin-point-mall代码] isPreWareStock | ✅ 代码验证 |

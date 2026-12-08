# 知识关联图索引

> 基于 codegraph 分析和知识库内容自动生成。记录知识节点之间的引用关系。

## 业务规则 → 代码实现 映射

### fin-point-mall（新架构）

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| R001 | 兑换请求幂等 | fin-point-mall: ExchangeOrderDomainService.submitExchange | ✅ |
| R002 | 兑换提交Saga编排 | fin-point-mall: SagaStateMachineFactory | ✅ |
| R003 | 兑换取消Saga编排 | fin-point-mall: cancelExchange | ✅ |
| R004 | 兑换前置校验链 | fin-point-mall: ExchangeOrderCheckChainFactory | ✅ |
| R010 | SKU/自定义/商羚/伊藤可取消 | fin-point-mall: ExchangeWareTypeEnum.CAN_CANCEL | ✅ |
| R011 | 优惠券/权益/虚拟品不可取消 | fin-point-mall: ExchangeWareTypeEnum.CANNOT_CANCEL | ✅ |
| R012 | 部分类型仅成功后可取消 | fin-point-mall: ExchangeWareTypeEnum.CANNOT_CANCEL_ONLY_SUCCESS | ✅ |
| R020 | 纯积分/混合两种支付方式 | fin-point-mall: PayTypeEnum | ✅ |
| R021 | ERP订单需生成支付链接 | fin-point-mall: ExchangeOrderDomainService.submitExchange | ✅ |
| R022 | 优惠券使用UUID幂等 | fin-point-mall: UUIDCreator.create() | ✅ |
| R030 | 兑换单9种状态 | fin-point-mall: ExchangeOrderStatus | ✅ |
| R031 | 失败后库存自动回滚 | fin-point-mall: ExchangeOrderStatus | ✅ |
| R040 | 活动3种状态 | fin-point-mall: ActivityStatusEnum | ✅ |
| R041 | 仅活动商品兑换有效 | fin-point-mall: ExchangeTypeEnum @Deprecated | ✅ |
| R050 | 4种配送方式 | fin-point-mall: DeliveryModeEnum | ✅ |
| R051 | 仅快递需收货地址 | fin-point-mall: DeliveryModeEnum.needAddress | ✅ |
| R060 | ERP/SEP两种订单类型 | fin-point-mall: OrderTypeEnum | ✅ |
| R061 | ERP_SEP混合模式产品禁用 | fin-point-mall: OrderTypeEnum 注释 | ✅ |
| R070 | 兑换失败触发自动下架监控 | fin-point-mall: dontMonitorWareAutoDown | ✅ |
| R080 | SKU/VOP需初始化token | fin-point-mall: ExchangeWareTypeEnum.needInitToken | ✅ |
| R081 | SKU/VOP需搜索品牌名称 | fin-point-mall: needSearchBrandName | ✅ |
| R082 | 优惠券/权益需扩展字段 | fin-point-mall: needExt | ✅ |
| R083 | 自定义类型+优惠券支持预占库存 | fin-point-mall: isPreWareStock | ✅ |

### jd-sep（老架构）

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| — | 兑换全流程（R001-R083同等逻辑） | jd-sep: exchange/order/pay 模块 | ⚠️ 待细化 |

> jd-sep 老架构的规则-代码映射待逐条比对。当前业务规则均从 fin-point-mall 提取。

## 宪法 → 业务规则 映射

| 宪法条目 | 关联的业务规则 | 关系 |
|---------|-------------|------|
| C1 兑换请求幂等 | R001, R022 | implemented_by |
| C2 兑换事务最终一致(Saga) | R002, R003, R031 | implemented_by |
| C3 库存扣减原子性(分片+预占) | R083 | implemented_by |
| C4 不可取消商品类型严格遵守 | R010, R011, R012 | constrains |

## 模块 → 代码系统 映射

| 模块 (MOD-) | 主要代码系统 | 关系 |
|------------|------------|------|
| MOD-exchange (applications/exchange) | fin-point-mall (exchange域) + jd-sep (exchange/order/pay) | implemented_by |
| MOD-ware-stock (applications/ware-stock) | jd-sep (ware/activity/category) + fin-point-mall (stock/ware) | implemented_by |
| MOD-point-pay (applications/point-pay) | jd-sep (score/scoreChannel) + fin-point-mall (point/pay) | implemented_by |

## 架构层映射

| 架构节点 (ARCH-) | 关联知识 | 关系 |
|-----------------|---------|------|
| ARCH-capability-exchange | MOD-exchange, R001-R004, R030-R031, C1, C2 | part_of |
| ARCH-capability-ware-stock | MOD-ware-stock, R040-R041, R080-R083, C3 | part_of |
| ARCH-capability-point-pay | MOD-point-pay, R020-R022, C4 | part_of |
| ARCH-cross-call-fpm-to-sep | domains/finance/knowledge/architecture/cross-calls.md (JSF/RPC调用) | depends_on |
| ARCH-cross-call-sep-to-fpm | domains/finance/knowledge/architecture/cross-calls.md (MQ数据同步) | depends_on |
| ARCH-migration-dual-run | domains/finance/knowledge/architecture/migration-status.md (双跑阶段能力) | constrains |

## 悬空节点（有引用但未填充）

| 引用 ID | 被谁引用 | 状态 |
|---------|---------|------|
| R005-R009 | — | ⚠️ 规则编号空缺（R004→R010 之间无规则） |
| R013-R019 | — | ⚠️ 规则编号空缺（R012→R020 之间无规则） |
| R023-R029 | — | ⚠️ 规则编号空缺（R022→R030 之间无规则） |
| R032-R039 | — | ⚠️ 规则编号空缺（R031→R040 之间无规则） |
| R042-R049 | — | ⚠️ 规则编号空缺（R041→R050 之间无规则） |
| R052-R059 | — | ⚠️ 规则编号空缺（R051→R060 之间无规则） |
| R062-R069 | — | ⚠️ 规则编号空缺（R061→R070 之间无规则） |
| R071-R079 | — | ⚠️ 规则编号空缺（R070→R080 之间无规则） |
| jd-sep 规则映射 | R001-R083 | ⚠️ 老架构逐条映射待补充 |

## 矛盾检测

| 节点 A | 节点 B | 矛盾描述 | 状态 |
|--------|--------|---------|------|
| — | — | 暂未发现矛盾 | ✅ |

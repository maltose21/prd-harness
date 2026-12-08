# 积分商城 — 业务宪法 (Constitution)

> 不可违反的业务原则。PRD Phase 2 自动加载校验。
> 每条原则必须有 why（来源和原因）。
> 最后更新：2026-06-09 [from:代码分析]

### C1: 兑换请求必须幂等
- **规则**：相同 requestId 的重复请求必须返回已有兑换单，不得重复创建
- **Why**：防止重复扣积分。网络重试、用户重复点击等场景会产生重复请求
- **来源**：[from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange 幂等校验逻辑

### C2: 兑换事务必须保证最终一致（Saga回滚）
- **规则**：兑换提交/取消通过 Saga 状态机编排（创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果），任一步失败必须自动回滚已执行步骤
- **Why**：防止积分扣了但商品没发放，或库存扣了但订单没创建
- **来源**：[from:fin-point-mall代码] SagaStateMachineFactory.buildSubmitSagaStateMachine

### C3: 库存扣减必须原子性（分片+预占）
- **规则**：库存操作必须通过分片缓存+预占机制保证原子性
- **Why**：防止超卖。高并发场景下多个兑换请求同时扣减库存
- **来源**：[from:fin-point-mall代码] StockSliceService, isPreWareStock

### C4: 不可取消的商品类型严格遵守
- **规则**：优惠券、权益商品、虚拟商品、京豆等标记为 CANNOT_CANCEL 的商品类型，在任何场景下不得允许取消
- **Why**：已发放的虚拟资产（优惠券已到账、权益已领取、京豆已发放）无法回收
- **来源**：[from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange

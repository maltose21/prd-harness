# fin-point-mall 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3/§7 + 源码 file:line 核验。
> 入参出参以业务语言描述；类名/方法名仅作 file:line 证据保留（代码真相层）。

## 核心 Service 入口（对外提供，client/fin-pointmall-api & shop-api）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| ExchangeOrderCommandApi.submitExchange | C 端提交兑换（触发 8 步提交 Saga） | BR-FPM-01/04/05 |
| ExchangeOrderCommandApi.cancelExchange | C 端取消兑换（触发 6 步取消 Saga） | BR-FPM-02/18/19 |
| ExchangeOrderCommandApi.updateOrderStatus | 订单状态更新 | — |
| ExchangeOrderQueryApi | C 端兑换单查询（ES+DB） | — |
| ExchangeOrderLogQueryApi | 兑换单日志分页查询 | — |
| ActivityWareQueryApi | 活动商品查询 | — |
| ExchangeOrderLimitCacheCleanApi / BackupSyncApi | 限购缓存清理 / 备份同步 | BR-FPM-24/48 |
| ShopExchangeOrderQueryApi | Shop 端兑换单查询 | — |
| AdminOptApi | Shop 端管理操作 | — |

> 对外入口实现：ExchangeOrderCommandApiImpl.java:39-46（C 端 Command）。读写分离：Command（写）/ Query（读）。

## 兑换提交主流程调用链（8 步 Saga）

```
ExchangeOrderCommandApi.submitExchange  (client)
  → ExchangeOrderDomainService.submitExchange (domain:56-114)
      → 16 步前置校验责任链 (ExchangeOrderCheckChainFactory:32-82)
          参数→限流→防重复提交→店铺→区域黑名单→活动→活动商品→幂等→用户→商品→运费→库存→兑换限制→积分余额→混合支付→权益预检
          [命中幂等 → 直接返回原单，不进入 Saga；BR-FPM-05]
      → 生成兑换单号 (pointmallSequence.getExchangeOrderSequence(userPin):78)
      → [若优惠券类] couponRequestId = 优惠券侧 UUID (:84-86；BR-FPM-07)
      → 提交 Saga (SagaStateMachineFactory.submitExchangeInstance:111-133)：
          ① 创建兑换单 createExchangeOrderAction
          ② 扣库存缓存 deductActivityWareStockCacheAction
          ③ 扣限购次数缓存 deductUserLimitCountCacheAction
          ④ 扣用户积分 deductUserPointAction  ← 经 PointGateway 调京豆 JSF（消费语义）
          ⑤ 加促销 token addPromotionTokenUserAction
          ⑥ 发权益 sendRightsAction        ← 按商品类型路由 Handler
          ⑦ 删促销 token deletePromotionTokenUserAction
          ⑧ 更新兑换结果 updateExchangeResultAction (FailStrategy.Retry)
          整体失败策略=CompensateAsync，retryCount=0，failMax=1
      → [ERP 订单] 生成支付链接；失败不致整单失败，提示去详情重发支付 (:107-110；BR-FPM-44)
```

**提交核心入参**（业务语言）：用户标识(pin) + 店铺 + 活动/活动商品 + 商品类型 + 兑换数量 + 请求 id(幂等键) + 收货/运费信息(实物)。
**提交核心出参**：兑换单号、兑换状态、积分扣减结果、权益发放结果、（实物）支付链接。

## 兑换取消主流程调用链（6 步补偿 Saga）

```
ExchangeOrderCommandApi.cancelExchange  (client)
  → ExchangeOrderDomainService.cancelExchange (domain:118-146)
      → 取消前置校验 (CancelExchangeOrderCheckHandler)：
          兑换单 id 分布式锁(过期1秒,防快速重复:45,64-73)→ 跨店越权拦截(shopId 比对:82-86)
          → 取消中/已取消幂等拦截(:87-92) → ERP 订单禁用户主动取消(:93-98)
          → 积分状态可取消判定(仅"已扣减/无需扣减":106-110)
          → 权益可取消校验(checkCanCancelRights:112-121)
          → [仅回滚积分 rollbackType=1] 命中 DUCC 店铺×商品类型白名单(:124-144)
      → 取消 Saga (SagaStateMachineFactory.cancelExchangeInstance:135-153)：
          ① 更新为取消中 dealCancelExchangeAction
          ② 取消权益 cancelRightsAction (Retry)
          ③ 回滚用户积分 rollbackUserPointAction (Retry)  ← 经 PointGateway 调京豆 JSF
          ④ 回滚限购缓存 rollbackUserLimitCountCacheAction (Retry)
          ⑤ 回滚库存缓存 rollbackStockCacheAction (Retry)
          ⑥ 更新为已取消 cancelExchangeAction (Retry)
          整体=CompensateAsync，retryCount=0，failMax=1
```

**取消核心入参**：兑换单号 + 用户标识 + 店铺 + 回滚类型(ALL=回滚积分+作废权益 / 仅回滚积分)。
**取消核心出参**：取消结果（成功/失败原因）。

## 京豆/积分扣减·回滚·查余额（消费侧接缝）

> 本仓消费京豆的唯一接缝。京豆台账 SoT 不在本仓。

| 能力 | 本仓入口 | 下游京豆通道 | 证据 |
|------|---------|------------|------|
| 扣减京豆 | PointService.deductPoint | JingBeanJsfFacade.consumeBeans（消费语义） | PointGatewayImpl.java:107 |
| 回滚京豆 | PointService.rollbackPoint / rollbackDeductPointFromCancel | JingBeanJsfFacade.rollbackeBeans | PointGatewayImpl.java:148 |
| 查京豆余额 | PointService.getUserPointBalance | JingBeanJsfFacade.balanceBeans | PointGatewayImpl.java:188-203 |

- 京豆 JSF 实例按 (pointsType, site, tenantId, businessGroup) 多租户动态构建（pointsBeanFactory.buildJingBeanJsfFacade，PointGatewayImpl.java:164-176）；京豆只是其一积分供应商（日志可见"青绿积分"）。
- 扣减成功判定：RPC code∈{SUCCESS, REPEAT, ROLLED_BACK_TRANSACTION} 视为成功（PointGatewayImpl.java:205-214，isRPCResultError/isRPCResultSuccess）。
- 扣减失败码语义：0003=积分不足、0004=已兑换过(重复)、其他=系统错误（DeductUserPointActionImpl.java:127-137）。[BR-FPM-08]

**扣减核心入参**（业务语言）：用户标识 + 京豆数量 + 店铺/活动来源 + 业务交易标识 + 操作备注。
**扣减核心出参**：扣减结果（成功/失败码）、扣减时间。

## 跨系统接口

接收（作为被调方，client 提供）：
| 调用方 | 入口 | 场景 |
|--------|------|------|
| C 端兑换前端 | ExchangeOrderCommandApi(submit/cancel/updateOrderStatus) | 提交/取消兑换 |
| C 端兑换前端 | ExchangeOrderQueryApi / ExchangeOrderLogQueryApi | 兑换单/日志查询 |
| Shop 端运营后台 | ShopExchangeOrderQueryApi / AdminOptApi | 商家侧查询/管理 |

发起（作为调用方，infra-api 45 个 Gateway）：
| 被调方 | 场景 | 证据 |
|--------|------|------|
| 积分中台京豆 JSF（PointGateway→JingBeanJsfFacade） | 扣减/回滚/查京豆（消费侧） | PointGatewayImpl.java:107,148,201 |
| CouponGateway / CouponPackageGateway / Vircard/Vsc / JdExpress / JdHealth / JdRead / PayCoupon / PlusCooperator / JdPassSubmitOrderGateway | 10 类权益发放/取消/补偿 | rights/handler/impl/ |
| UserGateway / PlusGateway / PinGroupCheckGateWay / RiskServiceGateway / AreaStockGateway / BlackProvinceGateway | 用户/实名/PLUS/人群包/风控/区域库存校验 | checkhandler/ |
| PayPlatformGateway / MixPayGateway / PromotionGateway | 支付链接/混合支付/促销 token | — |
| SyncExchangeOrderLimitGateway / DeductUserLimitCountGateway / WareBaseInfoGateway | 限购/商品基础信息 | — |

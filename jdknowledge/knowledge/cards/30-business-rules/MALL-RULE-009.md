---
schema_version: 1
id: MALL-RULE-009
type: business-rule
title: fin-point-mall · business-rules ·…（3）
domain: mall
tags:
- business-rules
- TRD-批次1-fin-point-mall
- mall
- fin-point-mall:business-rules#TRD-批次1-fin-point-mall
summary: '[TRD-批次1-fin-point-mall] - [fin-point-mall-R007] ExchangeOrderCommandApiImpl.submitExchange :活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:business-rules#TRD-批次1-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 18
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: section
  trigger: TRD-批次1-fin-point-mall
  conclusion: '[TRD-批次1-fin-point-mall] - [fin-point-mall-R007] ExchangeOrderCommandApiImpl.submitExchange :活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · business-rules ·…（3）

## 定义
[TRD-批次1-fin-point-mall] - [fin-point-mall-R007] ExchangeOrderCommandApiImpl.submitExchange :活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见…

## 结构
#### [TRD-批次1-fin-point-mall]

- [fin-point-mall-R007] `ExchangeOrderCommandApiImpl.submitExchange`:活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）(来源:TRD-2026-H1-1-京豆商城设计+代码同步2026-11,last_verified:2026-11-02)。
- [fin-point-mall-R008] `ExchangeOrderCommandApiImpl.submitExchange`:开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段(来源:TRD-2026-H1-1-京豆商城设计,last_verified:2026-09-06)。
- [fin-point-mall-R009] `ExchangeOrderCommandApiImpl.cancelExchange`:取消兑换新增`rollbackType`，`DEFAULT`回收权益且退积分，`ONLY_POINT`仅退积分且不作废权益(来源:TRD-2026-H1-5-取消兑换回滚标识,last_verified:2026-09-06)。
- [fin-point-mall-R010] `ExchangeOrderCommandApiImpl.cancelExchange`:仅退积分能力受`only.support.rollback.points.shop.product.map`店铺+商品类型白名单控制，传错权益类型需抛错返回(来源:TRD-2026-H1-5-积分商城仅退积分,last_verified:2026-09-06)。
- [fin-point-mall-R011] `ExchangeOrderCommandApiImpl.submitExchange`:手机号-手机号模式下必须校验`ExchangeApiParam.userPhone`，订单完成后把手机号写入物流表并传给plus异业发放接口(来源:TRD-2026-H2-15-异业手机号模式,last_verified:2026-09-06)。
- [fin-point-mall-R012] `ExchangeOrderCommandApiImpl.submitExchange`:京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；风控范围已扩展至券包/寄件/健康问诊/读书/体检等五类权益，各权益独立降级开关与业务组白名单（见R019）(来源:TRD-2026-H1-20-京豆通uat风控+代码同步2026-11,last_verified:2026-11-02)。
- [fin-point-mall-R013] `AreaStockGatewayImpl.queryAreaStockStateGlobal`:ERP订单兑换校验库存状态时调用`AreaStockStateExport`查询区域库存，无货应在兑换校验/兑换接口拦截(来源:TRD-2025-Q3-17-ERP订单校验库存,代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal,last_verified:2026-09-06)。
- [fin-point-mall-R014] `ExchangeOrderCommandApi.submitExchange`:老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略(来源:TRD-2025-Q3-17-库存验资上线,代码已验证ExchangeOrderCommandApi.submitExchange,last_verified:2026-09-06)。
- [fin-point-mall-R015] `ActivityWareSliceUtil.buildStockSliceIdempotentKey`:库存分片幂等键按店铺、批次UUID和用户维度构造，回滚UUID需走同一幂等键模型防重复更新(来源:TRD-2025-Q4-更新库存幂等问题修复,代码已验证ActivityWareSliceUtil.buildStockSliceIdempotentKey,last_verified:2026-09-06)。
- [fin-point-mall-R016] `StockSliceRepositoryImpl`:库存缓存、已兑数量缓存和有货缓存使用`ActivityWareSliceUtil`统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径(来源:TRD-2025-Q3-23-库存架构升级,代码已验证StockSliceRepositoryImpl,last_verified:2026-09-06)。
- [fin-point-mall-R017] `PointGatewayImpl.rollBackScore`:新积分商城积分扣减回滚存在独立网关，取消/失败回滚需求需说明第二业务单号和回滚方向；本次增量：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE_ID+exchangeOrderId+"_BACK"。(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointGatewayImpl.rollBackScore+代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java:78#ScoreParamConverter 回滚参数转换,last_verified:2026-12-08)。
- [fin-point-mall-R018] `ExchangeOrderCommandApi.cancelExchange`:1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐(来源:TRD-2025-Q4-1_8plus需求,代码已验证ExchangeOrderCommandApi.cancelExchange,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |

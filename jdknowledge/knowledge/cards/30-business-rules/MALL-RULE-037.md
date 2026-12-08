---
schema_version: 1
id: MALL-RULE-037
type: business-rule
title: fin-point-mall · business-rules ·…（5）
domain: mall
tags:
- business-rules
- 代码同步2026-12-08-fin-point-mall
- mall
- fin-point-mall:business-rules#代码同步2026-12-08-fin-point-mall
summary: '[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R034] JdPayCouponWareTypeRecoveryStrategy.supports ：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD
  PAY COUPON(28)”：要求…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:business-rules#代码同步2026-12-08-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 50
  legacy_end_line: 55
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  rule_type: section
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: '[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R034] JdPayCouponWareTypeRecoveryStrategy.supports ：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD
    PAY COUPON(28)”：要求…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · business-rules ·…（5）

## 定义
[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R034] JdPayCouponWareTypeRecoveryStrategy.supports ：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD PAY COUPON(28)”：要求…

## 结构
#### [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R034] `JdPayCouponWareTypeRecoveryStrategy.supports`：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD_PAY_COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51#JdPayCouponWareTypeRecoveryStrategy.supports；fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/handler/CancelExchangeSagaExceptionHandler.java:90#CancelExchangeSagaExceptionHandler.validate,last_verified:2026-12-08)。
- [fin-point-mall-R036] `QueryBuilderConverter 时间窗口补齐`：订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84#QueryBuilderConverter 时间窗口补齐,last_verified:2026-12-08)。
- [fin-point-mall-R037] `JdPassSubmitOrderGatewayImpl.addStockParam`：通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:492#JdPassSubmitOrderGatewayImpl.addStockParam,last_verified:2026-12-08)。
- [fin-point-mall-R038] `OrderRightExpireGatewayImpl 权益过期终态校验`：权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRightExpireGatewayImpl.java:58#OrderRightExpireGatewayImpl 权益过期终态校验,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall` |

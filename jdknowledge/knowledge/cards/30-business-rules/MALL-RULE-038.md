---
schema_version: 1
id: MALL-RULE-038
type: business-rule
title: 当前异常恢复仅覆盖“取消兑换事务→CancelRightsActi…
domain: mall
tags:
- 当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD_PAY_COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询
- 恢复成功不等于已核验外部权益一致。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD PAY COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。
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
  legacy_id: fin-point-mall-R034
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 52
  legacy_end_line: 52
  last_verified_basis: legacy_last_verified
  code_anchor: JdPayCouponWareTypeRecoveryStrategy.supports
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD PAY COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 当前异常恢复仅覆盖“取消兑换事务→CancelRightsActi…

## 定义
当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD PAY COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。

## 结构
- [fin-point-mall-R034] `JdPayCouponWareTypeRecoveryStrategy.supports`：当前异常恢复仅覆盖“取消兑换事务→CancelRightsAction→JD_PAY_COUPON(28)”：要求订单仍在取消处理中；恢复将订单置为兑换成功、Saga 置为 A；未调用外部权益状态查询，恢复成功不等于已核验外部权益一致。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51#JdPayCouponWareTypeRecoveryStrategy.supports；fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/handler/CancelExchangeSagaExceptionHandler.java:90#CancelExchangeSagaExceptionHandler.validate,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall` |

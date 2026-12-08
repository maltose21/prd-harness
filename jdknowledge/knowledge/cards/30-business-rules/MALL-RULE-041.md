---
schema_version: 1
id: MALL-RULE-041
type: business-rule
title: 权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚…
domain: mall
tags:
- 权益过期消息增加终态幂等：订单失败/已回滚
- 或支付积分状态为已回滚/无需回滚时直接返回
- 不再重复进入取消链路。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。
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
  legacy_id: fin-point-mall-R038
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 55
  legacy_end_line: 55
  last_verified_basis: legacy_last_verified
  code_anchor: OrderRightExpireGatewayImpl 权益过期终态校验
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚…

## 定义
权益过期消息增加终态幂等：订单失败/已回滚，或支付积分状态为已回滚/无需回滚时直接返回，不再重复进入取消链路。

## 结构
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

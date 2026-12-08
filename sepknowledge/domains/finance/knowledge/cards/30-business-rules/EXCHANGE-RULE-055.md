---
schema_version: 1
id: EXCHANGE-RULE-055
type: business-rule
title: 异常取消 Saga 恢复边界（B-FIN-02）
domain: exchange
tags:
- 兑换
- 当前代码仅支持取消事务中
- 取消权益节点
- 白条券这一组合
- 把取消中的订单直接改为兑换成功
- 并把
- exchange
- exchange-business-rules-055
summary: 当前代码仅支持取消事务中、取消权益节点、白条券这一组合：把取消中的订单直接改为兑换成功，并把 Saga 改为成功终态；其他类型、节点和商品跳过。适用前提、是否须核验权益未取消及提交/库存同步是否仅可查询均待 PM-01，不得写成三种事务均可
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-055
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 178
  legacy_end_line: 178
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 2026-12-08 代码事实增量
  conclusion: 当前代码仅支持取消事务中、取消权益节点、白条券这一组合：把取消中的订单直接改为兑换成功，并把 Saga 改为成功终态；其他类型、节点和商品跳过。适用前提、是否须核验权益未取消及提交/库存同步是否仅可查询均待 PM-01，不得写成三种事务均可
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 异常取消 Saga 恢复边界（B-FIN-02）

## 定义
当前代码仅支持取消事务中、取消权益节点、白条券这一组合：把取消中的订单直接改为兑换成功，并把 Saga 改为成功终态；其他类型、节点和商品跳过。适用前提、是否须核验权益未取消及提交/库存同步是否仅可查询均待 PM-01，不得写成三种事务均可

## 结构
| 异常取消 Saga 恢复边界（B-FIN-02） | 当前代码仅支持取消事务中、取消权益节点、白条券这一组合：把取消中的订单直接改为兑换成功，并把 Saga 改为成功终态；其他类型、节点和商品跳过。适用前提、是否须核验权益未取消及提交/库存同步是否仅可查询均待 PM-01，不得写成三种事务均可恢复 | `[arch:fin-point-mall]` | [from:代码] fin-point-mall @ `bd614efd2`,`070572277` `CancelExchangeSagaExceptionHandler.java:47-96`；`JdPayCouponWareTypeRecoveryStrategy.java:51-84`；冲突见 `_meta/conflicts.md` PM-01 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量` |

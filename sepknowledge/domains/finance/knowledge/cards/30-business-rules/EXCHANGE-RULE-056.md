---
schema_version: 1
id: EXCHANGE-RULE-056
type: business-rule
title: 权益过期消息逆向幂等（B-FIN-04）
domain: exchange
tags:
- 兑换
- 权益过期消息除排除已取消外
- 还排除兑换失败
- 已回滚
- 以及积分已回滚或无需回滚的订单
- 避免终态订单重复进入取消链
- exchange
- exchange-business-rules-056
summary: 权益过期消息除排除已取消外，还排除兑换失败/已回滚，以及积分已回滚或无需回滚的订单，避免终态订单重复进入取消链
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
  legacy_id: exchange-business-rules-056
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 179
  legacy_end_line: 179
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 2026-12-08 代码事实增量
  conclusion: 权益过期消息除排除已取消外，还排除兑换失败/已回滚，以及积分已回滚或无需回滚的订单，避免终态订单重复进入取消链
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 权益过期消息逆向幂等（B-FIN-04）

## 定义
权益过期消息除排除已取消外，还排除兑换失败/已回滚，以及积分已回滚或无需回滚的订单，避免终态订单重复进入取消链

## 结构
| 权益过期消息逆向幂等（B-FIN-04） | 权益过期消息除排除已取消外，还排除兑换失败/已回滚，以及积分已回滚或无需回滚的订单，避免终态订单重复进入取消链 | `[arch:fin-point-mall]` | [from:代码] fin-point-mall @ `e31f1a2fa` `OrderRightExpireGatewayImpl.java:50-73` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量` |

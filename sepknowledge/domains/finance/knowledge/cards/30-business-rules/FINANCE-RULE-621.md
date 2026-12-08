---
schema_version: 1
id: FINANCE-RULE-621
type: business-rule
title: OW3 操作时限（领取超时）≠资产有效期
domain: finance
tags:
- OW3
- 操作时限
- 领取超时
- 资产有效期多长时间算
- 超时未领取
- 超时后退回到哪里
- 领取时限
- finance
summary: 多长时间算"超时未领取"？超时后退回到哪里？"领取时限"和"权益有效期"是两个不同时钟吗？待领期内权益自身到期的碰撞如何处理？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-OW3
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 168
  legacy_end_line: 168
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 多长时间算"超时未领取"？超时后退回到哪里？"领取时限"和"权益有效期"是两个不同时钟吗？待领期内权益自身到期的碰撞如何处理？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW3 操作时限（领取超时）≠资产有效期

## 定义
多长时间算"超时未领取"？超时后退回到哪里？"领取时限"和"权益有效期"是两个不同时钟吗？待领期内权益自身到期的碰撞如何处理？

## 结构
| OW3 | 操作时限（领取超时）≠资产有效期 | 多长时间算"超时未领取"？超时后退回到哪里？"领取时限"和"权益有效期"是两个不同时钟吗？待领期内权益自身到期的碰撞如何处理？ | 用户不知何时退回/退给谁/时钟碰撞 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |

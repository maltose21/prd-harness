---
schema_version: 1
id: EXCHANGE-RULE-026
type: business-rule
title: 盈余库存为算出值
domain: exchange
tags:
- 兑换
- 可兑数量
- 库存总量
- 已兑数量
- 是
- 实时算出
- exchange
- exchange-business-rules-026
summary: 可兑数量 = 库存总量 − 已兑数量，是实时算出的，不是单独存储的字段
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#库存 / 限购 / 积分扣减一致性模型
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-026
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 63
  legacy_end_line: 63
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 库存 / 限购 / 积分扣减一致性模型
  conclusion: 可兑数量 = 库存总量 − 已兑数量，是实时算出的，不是单独存储的字段
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 盈余库存为算出值

## 定义
可兑数量 = 库存总量 − 已兑数量，是实时算出的，不是单独存储的字段

## 结构
| 盈余库存为算出值 | 可兑数量 = 库存总量 − 已兑数量，是**实时算出**的，不是单独存储的字段 | `[arch:both]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#库存 / 限购 / 积分扣减一致性模型` |

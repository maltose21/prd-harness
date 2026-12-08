---
schema_version: 1
id: EXCHANGE-RULE-023
type: business-rule
title: 缓存实时扣减
domain: exchange
tags:
- 兑换
- 提交时
- 库存
- 限购次数
- 积分都从
- 缓存实时扣减
- exchange
- exchange-business-rules-023
summary: 提交时，库存、限购次数、积分都从缓存实时扣减，保证高并发下的下单时序正确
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
  legacy_id: exchange-business-rules-023
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 60
  legacy_end_line: 60
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 库存 / 限购 / 积分扣减一致性模型
  conclusion: 提交时，库存、限购次数、积分都从缓存实时扣减，保证高并发下的下单时序正确
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 缓存实时扣减

## 定义
提交时，库存、限购次数、积分都从缓存实时扣减，保证高并发下的下单时序正确

## 结构
| 缓存实时扣减 | 提交时，库存、限购次数、积分都从**缓存实时扣减**，保证高并发下的下单时序正确 | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#库存 / 限购 / 积分扣减一致性模型` |

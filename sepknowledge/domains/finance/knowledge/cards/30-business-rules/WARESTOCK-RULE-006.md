---
schema_version: 1
id: WARESTOCK-RULE-006
type: business-rule
title: 库存扣减原子性
domain: ware-stock
tags:
- 商品库存
- 双重防超卖
- 缓存层用原子扣减
- 原子脚本或分布式锁
- 数据库层用带条件更新
- 剩余库存够才扣成功
- ware-stock
- ware-stock-business-rules-006
summary: 双重防超卖：缓存层用原子扣减（原子脚本或分布式锁），数据库层用带条件更新（剩余库存够才扣成功）；全程不使用行级排他锁（无"先锁后改"）
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-006
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 19
  legacy_end_line: 19
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 业务规则
  conclusion: 双重防超卖：缓存层用原子扣减（原子脚本或分布式锁），数据库层用带条件更新（剩余库存够才扣成功）；全程不使用行级排他锁（无"先锁后改"）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存扣减原子性

## 定义
双重防超卖：缓存层用原子扣减（原子脚本或分布式锁），数据库层用带条件更新（剩余库存够才扣成功）；全程不使用行级排他锁（无"先锁后改"）

## 结构
| 库存扣减原子性 | **双重防超卖**：缓存层用原子扣减（原子脚本或分布式锁），数据库层用带条件更新（剩余库存够才扣成功）；**全程不使用行级排他锁（无"先锁后改"）** | `[arch:both]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |

---
schema_version: 1
id: WARESTOCK-RULE-032
type: business-rule
title: 缓存层
domain: ware-stock
tags:
- 商品库存
- 两套缓存扣减引擎并存
- 老式
- 分布式锁
- 单一库存键加锁串行扣减
- 新式
- ware-stock
- ware-stock-business-rules-032
summary: 两套缓存扣减引擎并存：老式分布式锁（单一库存键加锁串行扣减）+ 新式原子脚本（多维库存键，单脚本内原子扣减）
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#库存扣减的原子性与最终一致（核心）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-032
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 60
  legacy_end_line: 60
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存扣减的原子性与最终一致（核心）
  conclusion: 两套缓存扣减引擎并存：老式分布式锁（单一库存键加锁串行扣减）+ 新式原子脚本（多维库存键，单脚本内原子扣减）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 缓存层

## 定义
两套缓存扣减引擎并存：老式分布式锁（单一库存键加锁串行扣减）+ 新式原子脚本（多维库存键，单脚本内原子扣减）

## 结构
| 缓存层 | 两套缓存扣减引擎并存：老式**分布式锁**（单一库存键加锁串行扣减）+ 新式**原子脚本**（多维库存键，单脚本内原子扣减） | **原子脚本**扣减（按用户分片定位库存分片后，分片内原子扣减） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#库存扣减的原子性与最终一致（核心）` |

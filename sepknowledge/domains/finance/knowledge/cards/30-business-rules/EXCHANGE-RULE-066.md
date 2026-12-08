---
schema_version: 1
id: EXCHANGE-RULE-066
type: business-rule
title: 商品 / 库存 / 活动数据
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-005
summary: 商品 / 库存 / 活动数据 [arch:jd-sep] 新链路从老架构只读获取商品/库存/活动数据（数据源在老架构） [from:代码]
confidence: tentative
source_refs:
- applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-responsibilities-005
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 商品 / 库存 / 活动数据 [arch:jd-sep] 新链路从老架构只读获取商品/库存/活动数据（数据源在老架构） [from:代码]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商品 / 库存 / 活动数据

## 定义
商品 / 库存 / 活动数据 [arch:jd-sep] 新链路从老架构只读获取商品/库存/活动数据（数据源在老架构） [from:代码]

## 结构
| 商品 / 库存 / 活动数据 | `[arch:jd-sep]` | 新链路从老架构只读获取商品/库存/活动数据（数据源在老架构） [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）` |

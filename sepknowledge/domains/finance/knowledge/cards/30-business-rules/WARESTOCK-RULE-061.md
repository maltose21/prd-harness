---
schema_version: 1
id: WARESTOCK-RULE-061
type: business-rule
title: 下游只读消费
domain: ware-stock
tags:
- 商品库存
- fin
- point
- mall
- 新架构兑换链路
- ware-stock
- ware-stock-responsibilities-017
summary: fin-point-mall（新架构兑换链路）
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/responsibilities.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-responsibilities-017
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/responsibilities.md
  legacy_line: 50
  legacy_end_line: 50
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 上下游依赖
  conclusion: fin-point-mall（新架构兑换链路）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 下游只读消费

## 定义
fin-point-mall（新架构兑换链路）

## 结构
| 下游只读消费 | fin-point-mall（新架构兑换链路） | 共享数据库直读 + 库表变更消息只读 | 新架构**只读获取**商品/活动/库存，兑换时用本地缓存扣减；**非接口实时拉取**，**非双向同步**（更正旧表述「双向同步」）`[arch:fin-point-mall]` [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/responsibilities.md#上下游依赖` |

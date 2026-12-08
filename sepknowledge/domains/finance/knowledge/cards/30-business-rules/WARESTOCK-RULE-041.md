---
schema_version: 1
id: WARESTOCK-RULE-041
type: business-rule
title: 新架构兑换时通过接口实时拉取老架构的库存
domain: ware-stock
tags:
- 商品库存
- 新架构经
- 共享数据库直读
- 老架构库存库表
- 库表变更消息
- binlog
- ware-stock
- ware-stock-common-risks-001
summary: 新架构经共享数据库直读老架构库存库表 + 库表变更消息（binlog 消息）只读同步来获取库存，不是接口（RPC/JSF）拉取；兑换扣减落在新架构本地缓存。这是单向只读关系，非双向同步
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/common-risks.md#认知陷阱（错误认知 → 实际事实）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-common-risks-001
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/common-risks.md
  legacy_line: 14
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 认知陷阱（错误认知 → 实际事实）
  conclusion: 新架构经共享数据库直读老架构库存库表 + 库表变更消息（binlog 消息）只读同步来获取库存，不是接口（RPC/JSF）拉取；兑换扣减落在新架构本地缓存。这是单向只读关系，非双向同步
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新架构兑换时通过接口实时拉取老架构的库存

## 定义
新架构经共享数据库直读老架构库存库表 + 库表变更消息（binlog 消息）只读同步来获取库存，不是接口（RPC/JSF）拉取；兑换扣减落在新架构本地缓存。这是单向只读关系，非双向同步

## 结构
| 新架构兑换时**通过接口实时拉取**老架构的库存 | 新架构经**共享数据库直读**老架构库存库表 + **库表变更消息**（binlog 消息）只读同步来获取库存，**不是接口（RPC/JSF）拉取**；兑换扣减落在新架构**本地缓存**。这是单向只读关系，非双向同步 | `[arch:jd-sep]` 库表 / `[arch:fin-point-mall]` 只读 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/common-risks.md#认知陷阱（错误认知 → 实际事实）` |

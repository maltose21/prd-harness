---
schema_version: 1
id: WARESTOCK-RULE-007
type: business-rule
title: 库存最终一致
domain: ware-stock
tags:
- 商品库存
- 新架构兑换以
- 缓存为实时真相
- 实时扣减
- 数据库由
- 定时对账任务异步校准补偿
- ware-stock
- ware-stock-business-rules-007
summary: 新架构兑换以缓存为实时真相实时扣减，数据库由定时对账任务异步校准补偿，缓存与数据库之间为最终一致（非实时强一致）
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
  legacy_id: ware-stock-business-rules-007
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 新架构兑换以缓存为实时真相实时扣减，数据库由定时对账任务异步校准补偿，缓存与数据库之间为最终一致（非实时强一致）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存最终一致

## 定义
新架构兑换以缓存为实时真相实时扣减，数据库由定时对账任务异步校准补偿，缓存与数据库之间为最终一致（非实时强一致）

## 结构
| 库存最终一致 | 新架构兑换以**缓存为实时真相**实时扣减，数据库由**定时对账任务异步校准补偿**，缓存与数据库之间为**最终一致**（非实时强一致） | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |

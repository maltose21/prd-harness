---
schema_version: 1
id: WARESTOCK-RULE-042
type: business-rule
title: 库存强一致，任意时刻各处数字完全相等
domain: ware-stock
tags:
- 商品库存
- 新架构兑换从
- 本地缓存实时扣减
- 数据库由定时任务
- 异步对账
- 是
- ware-stock
- ware-stock-common-risks-002
summary: 新架构兑换从本地缓存实时扣减、数据库由定时任务异步对账，是最终一致（缓存为实时真相，数据库存在回源/对账延迟）；强一致只体现在老架构数据库这一真相源（写入时做库存校验扣减防超卖，缓存仅加速）。跨系统、缓存与数据库之间不可假设强一致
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
  legacy_id: ware-stock-common-risks-002
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/common-risks.md
  legacy_line: 15
  legacy_end_line: 15
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 认知陷阱（错误认知 → 实际事实）
  conclusion: 新架构兑换从本地缓存实时扣减、数据库由定时任务异步对账，是最终一致（缓存为实时真相，数据库存在回源/对账延迟）；强一致只体现在老架构数据库这一真相源（写入时做库存校验扣减防超卖，缓存仅加速）。跨系统、缓存与数据库之间不可假设强一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存强一致，任意时刻各处数字完全相等

## 定义
新架构兑换从本地缓存实时扣减、数据库由定时任务异步对账，是最终一致（缓存为实时真相，数据库存在回源/对账延迟）；强一致只体现在老架构数据库这一真相源（写入时做库存校验扣减防超卖，缓存仅加速）。跨系统、缓存与数据库之间不可假设强一致

## 结构
| 库存**强一致**，任意时刻各处数字完全相等 | 新架构兑换从**本地缓存实时扣减**、数据库由定时任务**异步对账**，是**最终一致**（缓存为实时真相，数据库存在回源/对账延迟）；**强一致只体现在老架构数据库这一真相源**（写入时做库存校验扣减防超卖，缓存仅加速）。跨系统、缓存与数据库之间**不可假设强一致** | `[arch:both]` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/common-risks.md#认知陷阱（错误认知 → 实际事实）` |

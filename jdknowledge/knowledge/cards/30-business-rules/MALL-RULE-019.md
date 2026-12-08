---
schema_version: 1
id: MALL-RULE-019
type: business-rule
title: 库存缓存、已兑数量缓存和有货缓存使用ActivityWareSli…
domain: mall
tags:
- 库存缓存、已兑数量缓存和有货缓存使用ActivityWareSliceUtil统一构造key
- 库存架构升级后PRD需说明缓存一致性与回滚路径
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 库存缓存、已兑数量缓存和有货缓存使用 ActivityWareSliceUtil 统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R016
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: StockSliceRepositoryImpl
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 库存缓存、已兑数量缓存和有货缓存使用 ActivityWareSliceUtil 统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存缓存、已兑数量缓存和有货缓存使用ActivityWareSli…

## 定义
库存缓存、已兑数量缓存和有货缓存使用 ActivityWareSliceUtil 统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径

## 结构
- [fin-point-mall-R016] `StockSliceRepositoryImpl`:库存缓存、已兑数量缓存和有货缓存使用`ActivityWareSliceUtil`统一构造key，库存架构升级后PRD需说明缓存一致性与回滚路径(来源:TRD-2025-Q3-23-库存架构升级,代码已验证StockSliceRepositoryImpl,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |

---
schema_version: 1
id: WARESTOCK-RULE-033
type: business-rule
title: 数据库层
domain: ware-stock
tags:
- 商品库存
- 带条件更新
- 剩余库存
- 本次扣减量
- 即
- 总库存
- ware-stock
- ware-stock-business-rules-033
summary: 带条件更新：剩余库存 ≥ 本次扣减量（即 总库存 ≥ 已占用 + 本次），不满足则本次更新不生效，以此防超卖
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
  legacy_id: ware-stock-business-rules-033
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 61
  legacy_end_line: 61
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存扣减的原子性与最终一致（核心）
  conclusion: 带条件更新：剩余库存 ≥ 本次扣减量（即 总库存 ≥ 已占用 + 本次），不满足则本次更新不生效，以此防超卖
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 数据库层

## 定义
带条件更新：剩余库存 ≥ 本次扣减量（即 总库存 ≥ 已占用 + 本次），不满足则本次更新不生效，以此防超卖

## 结构
| 数据库层 | **带条件更新**：剩余库存 ≥ 本次扣减量（即 总库存 ≥ 已占用 + 本次），不满足则本次更新不生效，以此防超卖 | 不在兑换实时路径校验数据库，由定时对账任务异步校准 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#库存扣减的原子性与最终一致（核心）` |

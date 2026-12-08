---
schema_version: 1
id: WARESTOCK-RULE-010
type: business-rule
title: 预占库存
domain: ware-stock
tags:
- 商品库存
- 自定义类型
- 含
- CUSTOM
- 共
- '18'
- ware-stock
- ware-stock-business-rules-010
summary: 自定义类型（含 CUSTOM 共 18 种自定义系列类型）和优惠券支持预占
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-023
fields:
  legacy_id: ware-stock-business-rules-010
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 自定义类型（含 CUSTOM 共 18 种自定义系列类型）和优惠券支持预占
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 预占库存

## 定义
自定义类型（含 CUSTOM 共 18 种自定义系列类型）和优惠券支持预占

## 结构
| 预占库存 | 自定义类型（含 CUSTOM 共 18 种自定义系列类型）和优惠券支持预占 | `[arch:fin-point-mall]` | R083 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-023`

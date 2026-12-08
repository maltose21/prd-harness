---
schema_version: 1
id: WARESTOCK-RULE-047
type: business-rule
title: 商品分类
domain: ware-stock
tags:
- 商品库存
- 维护
- 只读
- ware-stock
- ware-stock-responsibilities-003
summary: 维护 / 只读
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-responsibilities-003
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/responsibilities.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 维护 / 只读
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商品分类

## 定义
维护 / 只读

## 结构
| 商品分类 | `[arch:jd-sep]` 维护 / `[arch:fin-point-mall]` 只读 | 分类由 jd-sep 维护，fin-point-mall **只读获取** [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/responsibilities.md#系统归属（按能力行内标注）` |

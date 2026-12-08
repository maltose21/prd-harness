---
schema_version: 1
id: FINANCE-RULE-023
type: business-rule
title: 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预…
domain: finance
tags:
- 自定义类型商品
- CUSTOM及衍生类型共18种
- 和优惠券支持商品预占库存
- finance
- isPreWareStock
- finance-R083
summary: 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预占库存
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#商品属性规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R083
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 73
  legacy_end_line: 73
  last_verified_basis: legacy_last_verified
  code_anchor: isPreWareStock
  rule_type: rule
  trigger: 商品属性规则
  conclusion: 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预占库存
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预…

## 定义
自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预占库存

## 结构
| R083 | 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预占库存 | [from:fin-point-mall代码] isPreWareStock | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#商品属性规则` |

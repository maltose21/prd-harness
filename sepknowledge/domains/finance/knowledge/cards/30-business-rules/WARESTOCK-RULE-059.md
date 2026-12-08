---
schema_version: 1
id: WARESTOCK-RULE-059
type: business-rule
title: 新架构 fin-point-mall 当前仅对其中 9 类商品接入…
domain: ware-stock
tags:
- 商品库存
- ware-stock
- ware-stock-responsibilities-015
summary: 新架构 fin-point-mall 当前仅对其中 9 类商品 接入了权益发放/履约处理能力：京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包；其余类型在新架构 无对应处理器
  （兑换时报「未找到权益适配器」） [arch:fin-point-mall] […
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/responsibilities.md#商品类型体系（归属与新架构覆盖）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-responsibilities-015
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/responsibilities.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 商品类型体系（归属与新架构覆盖）
  conclusion: 新架构 fin-point-mall 当前仅对其中 9 类商品 接入了权益发放/履约处理能力：京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包；其余类型在新架构
    无对应处理器 （兑换时报「未找到权益适配器」） [arch:fin-point-mall] […
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新架构 fin-point-mall 当前仅对其中 9 类商品接入…

## 定义
新架构 fin-point-mall 当前仅对其中 9 类商品 接入了权益发放/履约处理能力：京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包；其余类型在新架构 无对应处理器 （兑换时报「未找到权益适配器」） [arch:fin-point-mall] […

## 结构
| 新架构 fin-point-mall 当前仅对其中 **9 类商品**接入了权益发放/履约处理能力：京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包；其余类型在新架构**无对应处理器**（兑换时报「未找到权益适配器」）| `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/responsibilities.md#商品类型体系（归属与新架构覆盖）` |

---
schema_version: 1
id: WARESTOCK-RULE-002
type: business-rule
title: 新架构权益覆盖
domain: ware-stock
tags:
- 商品库存
- '27'
- 类中新架构当前仅对
- '9'
- 类接入权益发放
- 履约能力
- ware-stock
- ware-stock-business-rules-002
summary: 27 类中新架构当前仅对 9 类接入权益发放/履约能力（京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包），其余类型在新架构无对应处理器（兑换报「未找到权益适配器」）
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
  legacy_id: ware-stock-business-rules-002
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 15
  legacy_end_line: 15
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 27 类中新架构当前仅对 9 类接入权益发放/履约能力（京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包），其余类型在新架构无对应处理器（兑换报「未找到权益适配器」）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新架构权益覆盖

## 定义
27 类中新架构当前仅对 9 类接入权益发放/履约能力（京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包），其余类型在新架构无对应处理器（兑换报「未找到权益适配器」）

## 结构
| 新架构权益覆盖 | 27 类中新架构当前仅对 9 类接入权益发放/履约能力（京东商品、内部优惠券、京东寄件、京东健康问诊、京东读书VIP、爱康国宾体检、科技券、PLUS异业、PLUS券包），其余类型在新架构无对应处理器（兑换报「未找到权益适配器」） | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |

---
schema_version: 1
id: WARESTOCK-RULE-012
type: business-rule
title: 归还盈余库存 — 商品类型限制
domain: ware-stock
tags:
- 商品库存
- 仅支持
- 京东商品
- SKU
- 优惠券
- COUPON
- ware-stock
- ware-stock-business-rules-012
summary: 仅支持：京东商品(SKU) + 优惠券(COUPON) + 自定义类大类（含 PLUS 异业、PLUS 券包等，共 18 种自定义系列类型）。其他商品类型（如京东自营实物、权益中心等）拒绝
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
  legacy_id: ware-stock-business-rules-012
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 仅支持：京东商品(SKU) + 优惠券(COUPON) + 自定义类大类（含 PLUS 异业、PLUS 券包等，共 18 种自定义系列类型）。其他商品类型（如京东自营实物、权益中心等）拒绝
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 归还盈余库存 — 商品类型限制

## 定义
仅支持：京东商品(SKU) + 优惠券(COUPON) + 自定义类大类（含 PLUS 异业、PLUS 券包等，共 18 种自定义系列类型）。其他商品类型（如京东自营实物、权益中心等）拒绝

## 结构
| 归还盈余库存 — 商品类型限制 | 仅支持：京东商品(SKU) + 优惠券(COUPON) + 自定义类大类（含 PLUS 异业、PLUS 券包等，共 18 种自定义系列类型）。其他商品类型（如京东自营实物、权益中心等）拒绝 | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |

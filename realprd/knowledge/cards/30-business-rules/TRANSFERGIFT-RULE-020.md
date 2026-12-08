---
schema_version: 1
id: TRANSFERGIFT-RULE-020
type: business-rule
title: scope boundary · 边界判定口诀（8）
domain: transfer-gift
tags:
- 边界判定口诀
- transfer-gift
- scope_boundary:边界判定口诀
summary: 边界判定口诀 - 先判发起、收礼还是退回。 - 先判卡类型，再写支持范围。 - 先判钱到谁，再写到账结果。 - 先判双方感知，再写通知。
confidence: tentative
source_refs:
- knowledge/product-prd-framework/03_domain_packs/transfer-gift/scope_boundary.md#边界判定口诀
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: scope_boundary:边界判定口诀
  legacy_type: section
  legacy_path: product-prd-framework/03_domain_packs/transfer-gift/scope_boundary.md
  legacy_line: 20
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 边界判定口诀
  conclusion: 边界判定口诀 - 先判发起、收礼还是退回。 - 先判卡类型，再写支持范围。 - 先判钱到谁，再写到账结果。 - 先判双方感知，再写通知。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# scope boundary · 边界判定口诀（8）

## 定义
边界判定口诀 - 先判发起、收礼还是退回。 - 先判卡类型，再写支持范围。 - 先判钱到谁，再写到账结果。 - 先判双方感知，再写通知。

## 结构
#### 边界判定口诀

- 先判发起、收礼还是退回。
- 先判卡类型，再写支持范围。
- 先判钱到谁，再写到账结果。
- 先判双方感知，再写通知。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-prd-framework/03_domain_packs/transfer-gift/scope_boundary.md#边界判定口诀` |

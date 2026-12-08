---
schema_version: 1
id: MEALCARD-RULE-023
type: business-rule
title: scope boundary · 边界判定口诀（2）
domain: meal-card
tags:
- 边界判定口诀
- meal-card
- scope_boundary:边界判定口诀
summary: 边界判定口诀 - 用户是否看见卡：先判模式，再写展示。 - 优惠是否生效：先判触点和卡模式，再写推荐或使用结果。 - 涉及次数：先判月卡次数账户是否参与，再写次数不足和到期影响。 - 涉及退款：先判是否已经离开卡中台主责，不能把退款主流程扩写进本域。
confidence: tentative
source_refs:
- knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md#边界判定口诀
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: scope_boundary:边界判定口诀
  legacy_type: section
  legacy_path: product-prd-framework/03_domain_packs/meal-card/scope_boundary.md
  legacy_line: 20
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 边界判定口诀
  conclusion: 边界判定口诀 - 用户是否看见卡：先判模式，再写展示。 - 优惠是否生效：先判触点和卡模式，再写推荐或使用结果。 - 涉及次数：先判月卡次数账户是否参与，再写次数不足和到期影响。 - 涉及退款：先判是否已经离开卡中台主责，不能把退款主流程扩写进本域。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# scope boundary · 边界判定口诀（2）

## 定义
边界判定口诀 - 用户是否看见卡：先判模式，再写展示。 - 优惠是否生效：先判触点和卡模式，再写推荐或使用结果。 - 涉及次数：先判月卡次数账户是否参与，再写次数不足和到期影响。 - 涉及退款：先判是否已经离开卡中台主责，不能把退款主流程扩写进本域。

## 结构
#### 边界判定口诀

- 用户是否看见卡：先判模式，再写展示。
- 优惠是否生效：先判触点和卡模式，再写推荐或使用结果。
- 涉及次数：先判月卡次数账户是否参与，再写次数不足和到期影响。
- 涉及退款：先判是否已经离开卡中台主责，不能把退款主流程扩写进本域。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md#边界判定口诀` |

---
schema_version: 1
id: RECOMMENDATION-RULE-029
type: business-rule
title: scope boundary · 边界判定口诀（5）
domain: recommendation
tags:
- 边界判定口诀
- recommendation
- scope_boundary:边界判定口诀
summary: 边界判定口诀 - 先分 E卡和购物卡，再写策略。 - 先分结算和商详，再写触发条件。 - 先分数据供给和档位决策，再写输入输出。 - 先定选取口径，再写推荐结果。
confidence: tentative
source_refs:
- knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md#边界判定口诀
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: scope_boundary:边界判定口诀
  legacy_type: section
  legacy_path: product-prd-framework/03_domain_packs/recommendation/scope_boundary.md
  legacy_line: 20
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 边界判定口诀
  conclusion: 边界判定口诀 - 先分 E卡和购物卡，再写策略。 - 先分结算和商详，再写触发条件。 - 先分数据供给和档位决策，再写输入输出。 - 先定选取口径，再写推荐结果。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# scope boundary · 边界判定口诀（5）

## 定义
边界判定口诀 - 先分 E卡和购物卡，再写策略。 - 先分结算和商详，再写触发条件。 - 先分数据供给和档位决策，再写输入输出。 - 先定选取口径，再写推荐结果。

## 结构
#### 边界判定口诀

- 先分 E卡和购物卡，再写策略。
- 先分结算和商详，再写触发条件。
- 先分数据供给和档位决策，再写输入输出。
- 先定选取口径，再写推荐结果。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md#边界判定口诀` |

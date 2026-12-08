---
schema_version: 1
id: BUSINESSRULES-RULE-012
type: business-rule
title: business-rules · 饭卡域规则
domain: business-rules
tags:
- 饭卡域规则
- business-rules
- business-rules:饭卡域规则
summary: 饭卡域规则 规则 适用范围 来源 --- ------ --------- ------ M1 商详/购物车/门详/到手价/结算 5 个场景均可触发饭卡推荐 品牌饭卡推荐 core/meal-card.md
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#饭卡域规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:饭卡域规则
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 141
  legacy_end_line: 145
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 饭卡域规则
  conclusion: 饭卡域规则 规则 适用范围 来源 --- ------ --------- ------ M1 商详/购物车/门详/到手价/结算 5 个场景均可触发饭卡推荐 品牌饭卡推荐 core/meal-card.md
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 饭卡域规则

## 定义
饭卡域规则 规则 适用范围 来源 --- ------ --------- ------ M1 商详/购物车/门详/到手价/结算 5 个场景均可触发饭卡推荐 品牌饭卡推荐 core/meal-card.md

## 结构
#### 饭卡域规则

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| M1 | 商详/购物车/门详/到手价/结算 5 个场景均可触发饭卡推荐 | 品牌饭卡推荐 | core/meal-card.md |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#饭卡域规则` |

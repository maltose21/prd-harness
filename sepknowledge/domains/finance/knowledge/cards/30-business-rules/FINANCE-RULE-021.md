---
schema_version: 1
id: FINANCE-RULE-021
type: business-rule
title: 仅SKU和VOP商品需要搜索品牌名称
domain: finance
tags:
- 仅SKU和VOP商品需要搜索品牌名称
- finance
- needSearchBrandName
- finance-R081
summary: 仅SKU和VOP商品需要搜索品牌名称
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
  legacy_id: finance-R081
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 71
  legacy_end_line: 71
  last_verified_basis: legacy_last_verified
  code_anchor: needSearchBrandName
  rule_type: rule
  trigger: 商品属性规则
  conclusion: 仅SKU和VOP商品需要搜索品牌名称
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 仅SKU和VOP商品需要搜索品牌名称

## 定义
仅SKU和VOP商品需要搜索品牌名称

## 结构
| R081 | 仅SKU和VOP商品需要搜索品牌名称 | [from:fin-point-mall代码] needSearchBrandName | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#商品属性规则` |

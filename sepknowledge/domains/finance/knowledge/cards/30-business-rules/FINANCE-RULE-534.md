---
schema_version: 1
id: FINANCE-RULE-534
type: business-rule
title: ERP SEP混合订单类型禁止使用
domain: finance
tags:
- ERP
- SEP混合订单类型禁止使用
- finance
- finance-LR-002
summary: ERP SEP混合订单类型禁止使用
confidence: tentative
source_refs:
- domains/finance/knowledge/learned-rules.md#learned-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-LR-002
  legacy_type: learned
  legacy_path: domains/finance/knowledge/learned-rules.md
  legacy_line: 38
  legacy_end_line: 46
  last_verified_basis: legacy_index_generated_at
  rule_type: learned
  trigger: learned-rules
  conclusion: ERP SEP混合订单类型禁止使用
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# ERP SEP混合订单类型禁止使用

## 定义
ERP SEP混合订单类型禁止使用

## 结构
##### LR-002: ERP_SEP混合订单类型禁止使用
- **规则**：OrderTypeEnum中存在ERP_SEP混合模式(类型3)，但产品明确不允许使用
- **来源**：代码分析 R061 + fin-point-mall代码注释"实际产品不允许"，2026-06-09
- **适用场景**：涉及订单类型选择的需求
- **置信度**：weak（代码验证，待PM确认是否仍然成立）
- **最后引用**：2026-06-12

#### 积分商城 — 支付规则

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/learned-rules.md#learned-rules` |

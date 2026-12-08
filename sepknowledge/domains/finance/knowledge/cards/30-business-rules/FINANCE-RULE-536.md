---
schema_version: 1
id: FINANCE-RULE-536
type: business-rule
title: 非活动商品兑换类型已废弃
domain: finance
tags:
- 非活动商品兑换类型已废弃
- finance
- finance-LR-004
summary: 非活动商品兑换类型已废弃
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
  legacy_id: finance-LR-004
  legacy_type: learned
  legacy_path: domains/finance/knowledge/learned-rules.md
  legacy_line: 56
  legacy_end_line: 61
  last_verified_basis: legacy_index_generated_at
  rule_type: learned
  trigger: learned-rules
  conclusion: 非活动商品兑换类型已废弃
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 非活动商品兑换类型已废弃

## 定义
非活动商品兑换类型已废弃

## 结构
##### LR-004: 非活动商品兑换类型已废弃
- **规则**：ExchangeTypeEnum.NOT_ACTIVITY已标记@Deprecated，当前系统仅支持活动商品兑换(ACTIVITY)，PRD中不应出现"非活动商品兑换"
- **来源**：代码分析 R041 + fin-point-mall @Deprecated标注，2026-06-09
- **适用场景**：涉及兑换类型判断、新功能设计时排除此路径
- **置信度**：weak（代码验证，待PM确认是否有恢复计划）
- **最后引用**：2026-06-12

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/learned-rules.md#learned-rules` |

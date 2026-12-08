---
schema_version: 1
id: COMMON-RULE-049
type: business-rule
title: prd-standard · 设计原则
domain: common
tags:
- prd-standard
- 设计原则
- common
- common:prd-standard.md#设计原则
summary: 设计原则
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#设计原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md#设计原则
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 5
  legacy_end_line: 11
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 设计原则
  conclusion: 设计原则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · 设计原则

## 定义
设计原则

## 结构
#### 设计原则

1. **完成标准可被机器验证** — 每条规则有明确的"验证方式"字段
2. **边界条件与完成标准一起定义** — 每条规则同时说明"什么情况下不适用"和"无法满足时怎么标记"
3. **失败有降级方案** — 任何标准不满足时都有明确的处理路径，不阻塞整个流程
4. **目标分层** — L0 是最低可交付、L1 是标准质量、L2 是卓越质量。可以说"达到 L1 但未达 L2"

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#设计原则` |

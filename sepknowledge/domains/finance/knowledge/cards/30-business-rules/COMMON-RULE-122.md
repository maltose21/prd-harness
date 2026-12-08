---
schema_version: 1
id: COMMON-RULE-122
type: business-rule
title: thinking-patterns-framework · M15…
domain: common
tags:
- thinking-patterns-framework
- 'M15: 切量/实验设计'
- common
- 'common:thinking-patterns-framework.md#M15: 切量/实验设计'
summary: 'M15: 切量/实验设计'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M15: 切量/实验设计'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M15: 切量/实验设计'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 277
  legacy_end_line: 286
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M15: 切量/实验设计'
  conclusion: 'M15: 切量/实验设计'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M15…

## 定义
M15: 切量/实验设计

## 结构
##### M15: 切量/实验设计

**触发**：新策略需要灰度验证

**PM 应展开**：分几组？每组策略？流量比？对照组？切量标识传递？未命中走什么逻辑？

**生成时自问**：这个策略是直接全量还是需要灰度？灰度方案写了吗？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M15: 切量/实验设计` |

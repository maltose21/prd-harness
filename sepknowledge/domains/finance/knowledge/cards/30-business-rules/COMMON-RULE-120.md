---
schema_version: 1
id: COMMON-RULE-120
type: business-rule
title: thinking-patterns-framework · M13…
domain: common
tags:
- thinking-patterns-framework
- 'M13: 显式划界"不做什么"'
- common
- 'common:thinking-patterns-framework.md#M13: 显式划界"不做什么"'
summary: 'M13: 显式划界"不做什么"'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M13: 显式划界"不做什么"'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M13: 显式划界"不做什么"'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 251
  legacy_end_line: 262
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M13: 显式划界"不做什么"'
  conclusion: 'M13: 显式划界"不做什么"'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M13…

## 定义
M13: 显式划界"不做什么"

## 结构
##### M13: 显式划界"不做什么"

**触发**：策略有多种可能路径

**PM 应展开**：为什么不用某方案？适用范围到哪里？

**颗粒度标准**：删除线保留被否决方案（决策痕迹），否定句显式划界。

**生成时自问**：有没有"看似应该做但其实不做"的场景？原因写了吗？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M13: 显式划界"不做什么"` |

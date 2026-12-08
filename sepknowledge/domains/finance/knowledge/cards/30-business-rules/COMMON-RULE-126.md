---
schema_version: 1
id: COMMON-RULE-126
type: business-rule
title: thinking-patterns-framework · 七、模…
domain: common
tags:
- thinking-patterns-framework
- 七、模式共现关系
- common
- common:thinking-patterns-framework.md#七、模式共现关系
summary: 七、模式共现关系
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#七、模式共现关系
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#七、模式共现关系
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 332
  legacy_end_line: 344
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 七、模式共现关系
  conclusion: 七、模式共现关系
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 七、模…

## 定义
七、模式共现关系

## 结构
#### 七、模式共现关系

| 主模式 | 常伴随 | 场景 |
|-------|--------|------|
| M4 反向穷举 | M7 条件分支树 | 先穷举"不做"，再对"做"的情况建分支 |
| M5 数值精确 | M6 选取四要素 | 算出多个候选值后需要选取 |
| M1 场景分治 | M2 调用时序 | 多场景各有多步调用 |
| M8 新旧对照 | M12 显式不变 | 策略变更时说明哪些变了、哪些没变 |
| M9 职责归属 | M10 透传vs加工 | 标注谁做什么后，紧跟标注数据怎么流 |
| M4 反向穷举 | M4a 反直觉例外 | 穷举后标注例外 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#七、模式共现关系` |

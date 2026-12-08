---
schema_version: 1
id: LEARNEDRULES-RULE-008
type: business-rule
title: learned-rules · 卡中台 — PRD分析方法（产品事…
domain: learned-rules
tags:
- 卡中台
- —
- PRD分析方法
- 产品事实vs实现事实
- learned-rules
- learned-rules:卡中台 — PRD分析方法（产品事实vs实现事实）
summary: 卡中台 — PRD分析方法（产品事实vs实现事实） LR-009 - 规则 ：从 Core 层（代码真相）取事实写 PRD 或做遗漏检测时，须区分 产品事实 （影响用户可见行为/业务决策结果/产研对接真实需要）与 实现事实 （内部调用机制/触发时机/策略类路由/异步驱动方式，不改变产品规则结果）。实现事实仅用于内部验…
confidence: tentative
source_refs:
- knowledge/domain/learned-rules.md#卡中台 — PRD分析方法（产品事实vs实现事实）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: learned-rules:卡中台 — PRD分析方法（产品事实vs实现事实）
  legacy_type: section
  legacy_path: domain/learned-rules.md
  legacy_line: 94
  legacy_end_line: 103
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡中台 — PRD分析方法（产品事实vs实现事实）
  conclusion: 卡中台 — PRD分析方法（产品事实vs实现事实） LR-009 - 规则 ：从 Core 层（代码真相）取事实写 PRD 或做遗漏检测时，须区分 产品事实 （影响用户可见行为/业务决策结果/产研对接真实需要）与 实现事实
    （内部调用机制/触发时机/策略类路由/异步驱动方式，不改变产品规则结果）。实现事实仅用于内部验…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# learned-rules · 卡中台 — PRD分析方法（产品事…

## 定义
卡中台 — PRD分析方法（产品事实vs实现事实） LR-009 - 规则 ：从 Core 层（代码真相）取事实写 PRD 或做遗漏检测时，须区分 产品事实 （影响用户可见行为/业务决策结果/产研对接真实需要）与 实现事实 （内部调用机制/触发时机/策略类路由/异步驱动方式，不改变产品规则结果）。实现事实仅用于内部验…

## 结构
#### 卡中台 — PRD分析方法（产品事实vs实现事实）

##### LR-009
- **规则**：从 Core 层（代码真相）取事实写 PRD 或做遗漏检测时，须区分**产品事实**（影响用户可见行为/业务决策结果/产研对接真实需要）与**实现事实**（内部调用机制/触发时机/策略类路由/异步驱动方式，不改变产品规则结果）。实现事实仅用于内部验证，**不进 PRD 正文**，Reviewer 也不得将其当作"遗漏"要求补全。
- **置信度**：confirmed
- **来源**：PRD-2026-007 效果验证 2026-06-18。具体：Reviewer 把"结算经试金石/商详直接触发新人标"（纯触发时机、产品结果一致）当 L1 缺陷要求补全，PM对比人工PRD指出此为 over-engineering，产品PRD只需"查营销标签判新老用户"。
- **适用范围**：prd-writer 取 Core 事实 + prd-reviewer D5/D7 遗漏与思维完整性检查
- **适用环节**：prd-writer「Core 优先的边界」段（产品事实 vs 实现事实判据）+ prd-reviewer D5 前置过滤 + prd-reviewer D7
- **原因**：违反核心原则2（全文业务语言）+ 原则4（代码知识仅用于识别技术风险，触发时机非技术风险）。判据：这条不写，用户可见行为或业务结果会变吗？不会 → 不写。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/learned-rules.md#卡中台 — PRD分析方法（产品事实vs实现事实）` |

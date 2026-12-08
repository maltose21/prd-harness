---
schema_version: 1
id: AGGREGATE-RULE-008
type: business-rule
title: config-and-rules · 5. 溯源指针（查详细看哪个…
domain: aggregate
tags:
- '5.'
- 溯源指针
- 查详细看哪个
- core
- aggregate
- config-and-rules:5. 溯源指针（查详细看哪个 core）
summary: 5. 溯源指针（查详细看哪个 core） 想查 详细 Core 文件 ------ -------------- 某开关关闭的完整降级行为 对应 core/{module}.md 的"配置开关"章节 推档位某版本的完整计算逻辑
  core/recommendation.md §档位计算方法（calculateVersi…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/config-and-rules.md#5. 溯源指针（查详细看哪个 core）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: config-and-rules:5. 溯源指针（查详细看哪个 core）
  legacy_type: section
  legacy_path: core/_aggregate/config-and-rules.md
  legacy_line: 165
  legacy_end_line: 175
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. 溯源指针（查详细看哪个 core）
  conclusion: 5. 溯源指针（查详细看哪个 core） 想查 详细 Core 文件 ------ -------------- 某开关关闭的完整降级行为 对应 core/{module}.md 的"配置开关"章节 推档位某版本的完整计算逻辑
    core/recommendation.md §档位计算方法（calculateVersi…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# config-and-rules · 5. 溯源指针（查详细看哪个…

## 定义
5. 溯源指针（查详细看哪个 core） 想查 详细 Core 文件 ------ -------------- 某开关关闭的完整降级行为 对应 core/{module}.md 的"配置开关"章节 推档位某版本的完整计算逻辑 core/recommendation.md §档位计算方法（calculateVersi…

## 结构
#### 5. 溯源指针（查详细看哪个 core）

| 想查 | 详细 Core 文件 |
|------|--------------|
| 某开关关闭的完整降级行为 | 对应 core/{module}.md 的"配置开关"章节 |
| 推档位某版本的完整计算逻辑 | core/recommendation.md §档位计算方法（calculateVersion 版本分发）+ §关键计算细节 |
| 选卡 PK 完整优先级 | core/recommendation.md §可再享楼层选卡规则 |
| 提单档位校验完整规则 | core/recharge.md §4.1 checkRechargeInfo |
| 某活动类型的完整操作集 | core/recharge.md §10 + core/meal-card.md §2 |
| 状态机各状态的 nextOptSet | core/recharge.md §8 |
| 某玩法的完整字段/出参 | 对应 core/{module}.md 的玩法章节 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/config-and-rules.md#5. 溯源指针（查详细看哪个 core）` |

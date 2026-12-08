---
schema_version: 1
id: LEARNEDRULES-RULE-003
type: business-rule
title: learned-rules · 卡中台 — 活动判断
domain: learned-rules
tags:
- 卡中台
- —
- 活动判断
- learned-rules
- learned-rules:卡中台 — 活动判断
summary: 卡中台 — 活动判断 LR-003 - 规则 ："进行中"活动判断委托激励系统，卡中台不做二次时间判断 - 置信度 ：confirmed - 来源 ：PRD-2026-001 Round1 Q4，PM明确指示 - 适用范围 ：活动状态相关逻辑
confidence: tentative
source_refs:
- knowledge/domain/learned-rules.md#卡中台 — 活动判断
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: learned-rules:卡中台 — 活动判断
  legacy_type: section
  legacy_path: domain/learned-rules.md
  legacy_line: 42
  legacy_end_line: 49
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡中台 — 活动判断
  conclusion: 卡中台 — 活动判断 LR-003 - 规则 ："进行中"活动判断委托激励系统，卡中台不做二次时间判断 - 置信度 ：confirmed - 来源 ：PRD-2026-001 Round1 Q4，PM明确指示 - 适用范围
    ：活动状态相关逻辑
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# learned-rules · 卡中台 — 活动判断

## 定义
卡中台 — 活动判断 LR-003 - 规则 ："进行中"活动判断委托激励系统，卡中台不做二次时间判断 - 置信度 ：confirmed - 来源 ：PRD-2026-001 Round1 Q4，PM明确指示 - 适用范围 ：活动状态相关逻辑

## 结构
#### 卡中台 — 活动判断

##### LR-003
- **规则**："进行中"活动判断委托激励系统，卡中台不做二次时间判断
- **置信度**：confirmed
- **来源**：PRD-2026-001 Round1 Q4，PM明确指示
- **适用范围**：活动状态相关逻辑

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/learned-rules.md#卡中台 — 活动判断` |

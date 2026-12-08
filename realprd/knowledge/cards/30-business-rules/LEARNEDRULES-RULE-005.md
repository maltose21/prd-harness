---
schema_version: 1
id: LEARNEDRULES-RULE-005
type: business-rule
title: learned-rules · 卡中台 — PRD分析方法
domain: learned-rules
tags:
- 卡中台
- —
- PRD分析方法
- learned-rules
- learned-rules:卡中台 — PRD分析方法
summary: 卡中台 — PRD分析方法 LR-005 - 规则 ：BRD评审待办中@其他系统负责人的决策点，不应作为卡中台PRD的[产品]追问项 - 置信度 ：confirmed - 来源 ：PRD-2026-003 PM纠正 2026-06-12
  - 适用范围 ：所有卡中台PRD分析 - 适用环节 ：extract Step5…
confidence: tentative
source_refs:
- knowledge/domain/learned-rules.md#卡中台 — PRD分析方法
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: learned-rules:卡中台 — PRD分析方法
  legacy_type: section
  legacy_path: domain/learned-rules.md
  legacy_line: 58
  legacy_end_line: 67
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡中台 — PRD分析方法
  conclusion: 卡中台 — PRD分析方法 LR-005 - 规则 ：BRD评审待办中@其他系统负责人的决策点，不应作为卡中台PRD的[产品]追问项 - 置信度 ：confirmed - 来源 ：PRD-2026-003 PM纠正
    2026-06-12 - 适用范围 ：所有卡中台PRD分析 - 适用环节 ：extract Step5…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# learned-rules · 卡中台 — PRD分析方法

## 定义
卡中台 — PRD分析方法 LR-005 - 规则 ：BRD评审待办中@其他系统负责人的决策点，不应作为卡中台PRD的[产品]追问项 - 置信度 ：confirmed - 来源 ：PRD-2026-003 PM纠正 2026-06-12 - 适用范围 ：所有卡中台PRD分析 - 适用环节 ：extract Step5…

## 结构
#### 卡中台 — PRD分析方法

##### LR-005
- **规则**：BRD评审待办中@其他系统负责人的决策点，不应作为卡中台PRD的[产品]追问项
- **置信度**：confirmed
- **来源**：PRD-2026-003 PM纠正 2026-06-12
- **适用范围**：所有卡中台PRD分析
- **适用环节**：extract Step5 追问生成 + prd-writer Rule1（追问前过滤）+ scope-filter
- **原因**：@他系统负责人的决策点不是卡中台职责范围，追问它会越界、且 PM 无法代答，制造无效追问噪音。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/learned-rules.md#卡中台 — PRD分析方法` |

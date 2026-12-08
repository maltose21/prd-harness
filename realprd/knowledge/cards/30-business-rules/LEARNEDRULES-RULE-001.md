---
schema_version: 1
id: LEARNEDRULES-RULE-001
type: business-rule
title: learned-rules · 规则格式
domain: learned-rules
tags:
- 规则格式
- learned-rules
- learned-rules:规则格式
summary: 规则格式 每条规则包含： - 规则 ：具体内容 - 置信度 ：weak（确认 1 次） confirmed（确认 ≥2 次或 PM 明确指示） - 来源 ：哪个 PRD session 的哪轮对话 - 适用范围 ：什么场景下生效
  关联触发规则额外包含： - 类型 ：关联触发 - 触发概念 ：PRD 中出现此概念时触发…
confidence: tentative
source_refs:
- knowledge/domain/learned-rules.md#规则格式
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: learned-rules:规则格式
  legacy_type: section
  legacy_path: domain/learned-rules.md
  legacy_line: 5
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 规则格式
  conclusion: 规则格式 每条规则包含： - 规则 ：具体内容 - 置信度 ：weak（确认 1 次） confirmed（确认 ≥2 次或 PM 明确指示） - 来源 ：哪个 PRD session 的哪轮对话 - 适用范围 ：什么场景下生效
    关联触发规则额外包含： - 类型 ：关联触发 - 触发概念 ：PRD 中出现此概念时触发…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# learned-rules · 规则格式

## 定义
规则格式 每条规则包含： - 规则 ：具体内容 - 置信度 ：weak（确认 1 次） confirmed（确认 ≥2 次或 PM 明确指示） - 来源 ：哪个 PRD session 的哪轮对话 - 适用范围 ：什么场景下生效 关联触发规则额外包含： - 类型 ：关联触发 - 触发概念 ：PRD 中出现此概念时触发…

## 结构
#### 规则格式

每条规则包含：
- **规则**：具体内容
- **置信度**：weak（确认 1 次）| confirmed（确认 ≥2 次或 PM 明确指示）
- **来源**：哪个 PRD session 的哪轮对话
- **适用范围**：什么场景下生效

关联触发规则额外包含：
- **类型**：关联触发
- **触发概念**：PRD 中出现此概念时触发
- **必须关联**：触发后检查 PRD 是否包含此概念
- **原因**：为什么必须关联

PRD分析方法论规则额外包含：
- **适用环节**：指向具体 pipeline 锚点（如 `extract Step5` / `prd-writer Rule1` / `prd-reviewer D7`），供下游 agent 定位消费。区别于场景型的"适用范围"。
- **原因**：这条方法论解决了什么分析失效。
- 写入分组：`## 卡中台 — PRD分析方法`（及其子组）。方法论规则**不在 PRD 正文留 `[from:learned-rule]` 引用脚印**，故晋升不走引用计数。

---

<!-- 按 domain 分组，系统自动追加，PM 确认后才出现在这里 -->

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/learned-rules.md#规则格式` |

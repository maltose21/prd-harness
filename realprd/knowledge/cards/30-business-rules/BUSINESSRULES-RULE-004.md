---
schema_version: 1
id: BUSINESSRULES-RULE-004
type: business-rule
title: business-rules · 业务语言边界
domain: business-rules
tags:
- 业务语言边界
- business-rules
- business-rules:业务语言边界
summary: 业务语言边界 以下表达属于业务语言（可出现在 PRD）： - "调礼品卡系统查卡信息" 以下表达属于代码语言（不可出现在 PRD）： - "复用 xxx 模型" - "走 xxx RPC 通道" - "调用 xxxService"
  ---
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#业务语言边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:业务语言边界
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 47
  legacy_end_line: 58
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务语言边界
  conclusion: 业务语言边界 以下表达属于业务语言（可出现在 PRD）： - "调礼品卡系统查卡信息" 以下表达属于代码语言（不可出现在 PRD）： - "复用 xxx 模型" - "走 xxx RPC 通道" - "调用 xxxService"
    ---
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 业务语言边界

## 定义
业务语言边界 以下表达属于业务语言（可出现在 PRD）： - "调礼品卡系统查卡信息" 以下表达属于代码语言（不可出现在 PRD）： - "复用 xxx 模型" - "走 xxx RPC 通道" - "调用 xxxService" ---

## 结构
#### 业务语言边界

以下表达属于业务语言（可出现在 PRD）：
- "调礼品卡系统查卡信息"

以下表达属于代码语言（不可出现在 PRD）：
- "复用 xxx 模型"
- "走 xxx RPC 通道"
- "调用 xxxService"

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#业务语言边界` |

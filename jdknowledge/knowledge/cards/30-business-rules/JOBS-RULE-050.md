---
schema_version: 1
id: JOBS-RULE-050
type: business-rule
title: jingbean.dataBack.worker · busine…（2）
domain: jobs
tags:
- business-rules
- 使用提示
- jobs
- jingbean.dataBack.worker:business-rules#使用提示
summary: 使用提示 - PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system facts。 - 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
confidence: tentative
source_refs:
- applications/jingbean.dataBack.worker/system_facts/business-rules.md#使用提示
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean.dataBack.worker:business-rules#使用提示
  legacy_type: section
  legacy_path: applications/jingbean.dataBack.worker/system_facts/business-rules.md
  legacy_line: 14
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean.dataBack.worker
  rule_type: section
  trigger: 使用提示
  conclusion: 使用提示 - PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system facts。 - 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean.dataBack.worker · busine…（2）

## 定义
使用提示 - PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system facts。 - 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## 结构
#### 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md#使用提示` |

---
schema_version: 1
id: SHOPPINGBEANS-RULE-043
type: business-rule
title: admin.shoppingbeans.jd.local · co…（2）
domain: shoppingbeans
tags:
- common-risks
- PRD 检查建议
- shoppingbeans
- admin.shoppingbeans.jd.local:common-risks#PRD 检查建议
summary: PRD 检查建议 - 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。 - 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。 - 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md#PRD 检查建议
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:common-risks#PRD 检查建议
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: section
  trigger: PRD 检查建议
  conclusion: PRD 检查建议 - 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。 - 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。 - 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · co…（2）

## 定义
PRD 检查建议 - 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。 - 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。 - 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## 结构
#### PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md#PRD 检查建议` |

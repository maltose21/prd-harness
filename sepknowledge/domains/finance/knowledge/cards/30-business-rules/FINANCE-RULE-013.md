---
schema_version: 1
id: FINANCE-RULE-013
type: business-rule
title: 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成…
domain: finance
tags:
- 活动有3种状态
- 正常
- '1'
- 完成
- '2'
- 终止
- finance
- ActivityStatusEnum
summary: 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成对客户端均显示为"未终止"
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#活动规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R040
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityStatusEnum
  rule_type: rule
  trigger: 活动规则
  conclusion: 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成对客户端均显示为"未终止"
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成…

## 定义
活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成对客户端均显示为"未终止"

## 结构
| R040 | 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成对客户端均显示为"未终止" | [from:fin-point-mall代码] ActivityStatusEnum | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#活动规则` |

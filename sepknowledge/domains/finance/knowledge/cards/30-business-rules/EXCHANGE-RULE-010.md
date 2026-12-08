---
schema_version: 1
id: EXCHANGE-RULE-010
type: business-rule
title: 取消编排
domain: exchange
tags:
- 兑换
- 取消以状态机编排
- 按固定补偿顺序回退
- exchange
- exchange-business-rules-010
summary: 取消以状态机编排，按固定补偿顺序回退
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-003
fields:
  legacy_id: exchange-business-rules-010
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 取消以状态机编排，按固定补偿顺序回退
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 取消编排

## 定义
取消以状态机编排，按固定补偿顺序回退

## 结构
| 取消编排 | 取消以状态机编排，按固定补偿顺序回退 | `[arch:fin-point-mall]` | R003 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-003`

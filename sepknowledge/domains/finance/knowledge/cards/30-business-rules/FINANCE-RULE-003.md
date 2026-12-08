---
schema_version: 1
id: FINANCE-RULE-003
type: business-rule
title: 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚…
domain: finance
tags:
- 兑换取消采用Saga状态机
- 更新为取消中
- 取消权益
- 回滚积分
- 回滚限购次数
- 回滚库存
- finance
- SagaStateMachineFactory.buildCancelSagaStateMachine
summary: 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚限购次数→回滚库存→更新为已取消
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#兑换规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R003
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 13
  legacy_end_line: 13
  last_verified_basis: legacy_last_verified
  code_anchor: SagaStateMachineFactory.buildCancelSagaStateMachine
  rule_type: rule
  trigger: 兑换规则
  conclusion: 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚限购次数→回滚库存→更新为已取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚…

## 定义
兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚限购次数→回滚库存→更新为已取消

## 结构
| R003 | 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚限购次数→回滚库存→更新为已取消 | [from:fin-point-mall代码] SagaStateMachineFactory.buildCancelSagaStateMachine | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#兑换规则` |

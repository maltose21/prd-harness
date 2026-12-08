---
schema_version: 1
id: FINANCE-RULE-664
type: business-rule
title: thinking-model-checklist · 消费写类（兑…
domain: finance
tags:
- thinking-model-checklist
- 消费写类（兑换提交/积分扣减/库存扣减）
- finance
- finance:thinking-model-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）
summary: 消费写类（兑换提交/积分扣减/库存扣减）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 71
  legacy_end_line: 77
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 消费写类（兑换提交/积分扣减/库存扣减）
  conclusion: 消费写类（兑换提交/积分扣减/库存扣减）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 消费写类（兑…

## 定义
消费写类（兑换提交/积分扣减/库存扣减）

## 结构
##### 消费写类（兑换提交/积分扣减/库存扣减）
| 等级 | 必要模式组合 |
|------|------------|
| A级 | E6幂等键明确 + **涉库存则 STK2扣减校验前置(防超卖/为负)** + CN1扣减顺序(先占库存后扣积分) + COMP1部分成功补偿 |
| B级 | E6有 + 扣减顺序有但部分场景缺 + STK2有但不完整 |
| C级 | 幂等键缺失（双重扣减风险）或 STK2完全缺失（超卖/为负风险）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）` |

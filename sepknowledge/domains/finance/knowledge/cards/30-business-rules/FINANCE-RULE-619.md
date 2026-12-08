---
schema_version: 1
id: FINANCE-RULE-619
type: business-rule
title: OW1 方向决定目标账户 + 权属状态机
domain: finance
tags:
- OW1
- 方向决定目标账户
- 权属状态机收礼和退回是否共享同一套履约逻辑
- 目标账户随方向不同吗
- 收礼
- 收礼人
- 退回
- finance
summary: 收礼和退回是否共享同一套履约逻辑？目标账户随方向不同吗（收礼→收礼人，退回→发起人）？权属状态机(持有→转赠中→已领取/已退回/已撤回)中间态"权益属谁"是否明确？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-OW1
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 166
  legacy_end_line: 166
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 收礼和退回是否共享同一套履约逻辑？目标账户随方向不同吗（收礼→收礼人，退回→发起人）？权属状态机(持有→转赠中→已领取/已退回/已撤回)中间态"权益属谁"是否明确？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW1 方向决定目标账户 + 权属状态机

## 定义
收礼和退回是否共享同一套履约逻辑？目标账户随方向不同吗（收礼→收礼人，退回→发起人）？权属状态机(持有→转赠中→已领取/已退回/已撤回)中间态"权益属谁"是否明确？

## 结构
| OW1 | 方向决定目标账户 + 权属状态机 | 收礼和退回是否共享同一套履约逻辑？目标账户随方向不同吗（收礼→收礼人，退回→发起人）？权属状态机(持有→转赠中→已领取/已退回/已撤回)中间态"权益属谁"是否明确？ | 资产充错账户/归属不明 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |

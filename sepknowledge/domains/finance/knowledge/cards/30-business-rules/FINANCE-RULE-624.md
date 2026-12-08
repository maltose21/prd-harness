---
schema_version: 1
id: FINANCE-RULE-624
type: business-rule
title: OW6 权属预占-实扣-释放（类比库存 STK1/3）
domain: finance
tags:
- OW6
- 权属预占
- 实扣
- 释放
- 类比库存
- STK1
- '3'
- finance
summary: 扣减发生在发起瞬间还是领取瞬间？发起=权属预占/锁定（待领期锁发起方不可用、未属好友的托管态）；领取=实扣转移；超时/撤回=预占释放。待领期发起方能否主动撤回？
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
  legacy_id: finance-factor-OW6
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 171
  legacy_end_line: 171
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 扣减发生在发起瞬间还是领取瞬间？发起=权属预占/锁定（待领期锁发起方不可用、未属好友的托管态）；领取=实扣转移；超时/撤回=预占释放。待领期发起方能否主动撤回？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW6 权属预占-实扣-释放（类比库存 STK1/3）

## 定义
扣减发生在发起瞬间还是领取瞬间？发起=权属预占/锁定（待领期锁发起方不可用、未属好友的托管态）；领取=实扣转移；超时/撤回=预占释放。待领期发起方能否主动撤回？

## 结构
| OW6 | 权属预占-实扣-释放（类比库存 STK1/3）| 扣减发生在发起瞬间还是领取瞬间？发起=权属预占/锁定（待领期锁发起方不可用、未属好友的托管态）；领取=实扣转移；超时/撤回=预占释放。待领期发起方能否主动撤回？ | 待领期权益可被双花/撤回路径缺失 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |

---
schema_version: 1
id: FINANCE-RULE-620
type: business-rule
title: OW2 多写操作的资产状态一致性
domain: finance
tags:
- OW2
- 多写操作的资产状态一致性同一资产在流程中被几个独立写操作触碰
- 每个写失败的补偿是否各不相同
- 中间态
- 已锁未转
- 已转未通知
- 如何处理
- finance
summary: 同一资产在流程中被几个独立写操作触碰？每个写失败的补偿是否各不相同？中间态（已锁未转/已转未通知）如何处理？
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
  legacy_id: finance-factor-OW2
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 167
  legacy_end_line: 167
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 同一资产在流程中被几个独立写操作触碰？每个写失败的补偿是否各不相同？中间态（已锁未转/已转未通知）如何处理？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW2 多写操作的资产状态一致性

## 定义
同一资产在流程中被几个独立写操作触碰？每个写失败的补偿是否各不相同？中间态（已锁未转/已转未通知）如何处理？

## 结构
| OW2 | 多写操作的资产状态一致性 | 同一资产在流程中被几个独立写操作触碰？每个写失败的补偿是否各不相同？中间态（已锁未转/已转未通知）如何处理？ | 资产状态不一致悬挂 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |

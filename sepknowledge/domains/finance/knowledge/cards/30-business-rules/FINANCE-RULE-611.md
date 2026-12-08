---
schema_version: 1
id: FINANCE-RULE-611
type: business-rule
title: CN6 过期退触发源辨别
domain: finance
tags:
- CN6
- 过期退触发源辨别
- 自动退
- 由什么触发
- 过期
- mq
- 退款
- finance
summary: '"自动退"由什么触发——过期 mq、退款 mq、还是用户主动？多源汇入同一退分路径时如何消歧（同一套逻辑 or 分流）？触发源分不清会怎样？'
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#消费/核销类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-CN6
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 108
  legacy_end_line: 108
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: '"自动退"由什么触发——过期 mq、退款 mq、还是用户主动？多源汇入同一退分路径时如何消歧（同一套逻辑 or 分流）？触发源分不清会怎样？'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN6 过期退触发源辨别

## 定义
"自动退"由什么触发——过期 mq、退款 mq、还是用户主动？多源汇入同一退分路径时如何消歧（同一套逻辑 or 分流）？触发源分不清会怎样？

## 结构
| CN6 | 过期退触发源辨别 | "自动退"由什么触发——过期 mq、退款 mq、还是用户主动？多源汇入同一退分路径时如何消歧（同一套逻辑 or 分流）？触发源分不清会怎样？ | 触发源歧义导致重复退/漏退（真实坑：退款mq混手动退与过期退）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |

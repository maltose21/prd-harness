---
schema_version: 1
id: FINANCE-RULE-613
type: business-rule
title: CN8 可取消/可退窗口判定
domain: finance
tags:
- CN8
- 可取消
- 可退窗口判定什么状态才允许取消
- 退
- 券有效未过期
- 权益未使用
- 剩余次数
- finance
summary: 什么状态才允许取消/退——券有效未过期？权益未使用（剩余次数=总次数）？已发货不可退？窗口边界是什么？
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
  legacy_id: finance-factor-CN8
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 110
  legacy_end_line: 110
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 什么状态才允许取消/退——券有效未过期？权益未使用（剩余次数=总次数）？已发货不可退？窗口边界是什么？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN8 可取消/可退窗口判定

## 定义
什么状态才允许取消/退——券有效未过期？权益未使用（剩余次数=总次数）？已发货不可退？窗口边界是什么？

## 结构
| CN8 | 可取消/可退窗口判定 | 什么状态才允许取消/退——券有效未过期？权益未使用（剩余次数=总次数）？已发货不可退？窗口边界是什么？ | 已用/已过期资产被退导致套利或资损 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |

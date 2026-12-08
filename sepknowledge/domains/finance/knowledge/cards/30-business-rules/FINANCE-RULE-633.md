---
schema_version: 1
id: FINANCE-RULE-633
type: business-rule
title: LIM6 超限文案与降级
domain: finance
tags:
- LIM6
- 超限文案与降级达到限购时
- C
- 端展示什么
- 置灰
- 提示
- 已达上限
- finance
summary: 达到限购时 C 端展示什么（置灰/提示"已达上限"/隐藏）？老用户历史已超新规上限如何处理？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-LIM6
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 194
  legacy_end_line: 194
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  conclusion: 达到限购时 C 端展示什么（置灰/提示"已达上限"/隐藏）？老用户历史已超新规上限如何处理？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# LIM6 超限文案与降级

## 定义
达到限购时 C 端展示什么（置灰/提示"已达上限"/隐藏）？老用户历史已超新规上限如何处理？

## 结构
| LIM6 | 超限文案与降级 | 达到限购时 C 端展示什么（置灰/提示"已达上限"/隐藏）？老用户历史已超新规上限如何处理？ | 用户困惑/历史数据冲突 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★` |

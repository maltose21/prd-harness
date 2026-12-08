---
schema_version: 1
id: FINANCE-RULE-631
type: business-rule
title: LIM4 与库存预占的关系
domain: finance
tags:
- LIM4
- 与库存预占的关系限购校验在库存预占之前还是之后
- 两者都过才算占用成功
- 某一个失败时另一个如何释放
- finance
- finance-factor-LIM4
summary: 限购校验在库存预占之前还是之后？两者都过才算占用成功？某一个失败时另一个如何释放？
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
  legacy_id: finance-factor-LIM4
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 192
  legacy_end_line: 192
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  conclusion: 限购校验在库存预占之前还是之后？两者都过才算占用成功？某一个失败时另一个如何释放？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# LIM4 与库存预占的关系

## 定义
限购校验在库存预占之前还是之后？两者都过才算占用成功？某一个失败时另一个如何释放？

## 结构
| LIM4 | 与库存预占的关系 | 限购校验在库存预占之前还是之后？两者都过才算占用成功？某一个失败时另一个如何释放？ | 占了限购没占到库存(或反之)，额度悬挂 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★` |

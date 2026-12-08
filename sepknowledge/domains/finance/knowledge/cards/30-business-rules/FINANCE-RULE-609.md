---
schema_version: 1
id: FINANCE-RULE-609
type: business-rule
title: CN4 分摊取整与扣不尽余数
domain: finance
tags:
- CN4
- 分摊取整与扣不尽余数拆分整数金额到多资源时取整到分还是元
- 拆完差1分算谁的
- 多资源扣减时取整顺序
- finance
- finance-factor-CN4
summary: 拆分整数金额到多资源时取整到分还是元？拆完差1分算谁的？多资源扣减时取整顺序？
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
  legacy_id: finance-factor-CN4
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 106
  legacy_end_line: 106
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 拆分整数金额到多资源时取整到分还是元？拆完差1分算谁的？多资源扣减时取整顺序？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN4 分摊取整与扣不尽余数

## 定义
拆分整数金额到多资源时取整到分还是元？拆完差1分算谁的？多资源扣减时取整顺序？

## 结构
| CN4 | 分摊取整与扣不尽余数 | 拆分整数金额到多资源时取整到分还是元？拆完差1分算谁的？多资源扣减时取整顺序？ | 分摊金额对不平/差额无归属 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |

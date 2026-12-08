---
schema_version: 1
id: FINANCE-RULE-607
type: business-rule
title: CN2 不可逆写的校验前置与冲正
domain: finance
tags:
- CN2
- 不可逆写的校验前置与冲正核销是不可逆操作吗
- 写之前是否有可行性校验
- 避免扣了却提交失败
- 若核销成功但后续失败
- 是冲正还是真回滚
- 冲正本身失败怎么办
- finance
summary: 核销是不可逆操作吗？写之前是否有可行性校验（避免扣了却提交失败）？若核销成功但后续失败，是冲正还是真回滚？冲正本身失败怎么办？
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
  legacy_id: finance-factor-CN2
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 104
  legacy_end_line: 104
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 核销是不可逆操作吗？写之前是否有可行性校验（避免扣了却提交失败）？若核销成功但后续失败，是冲正还是真回滚？冲正本身失败怎么办？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN2 不可逆写的校验前置与冲正

## 定义
核销是不可逆操作吗？写之前是否有可行性校验（避免扣了却提交失败）？若核销成功但后续失败，是冲正还是真回滚？冲正本身失败怎么办？

## 结构
| CN2 | 不可逆写的校验前置与冲正 | 核销是不可逆操作吗？写之前是否有可行性校验（避免扣了却提交失败）？若核销成功但后续失败，是冲正还是真回滚？冲正本身失败怎么办？ | 积分已扣但订单未成（资产悬挂）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |

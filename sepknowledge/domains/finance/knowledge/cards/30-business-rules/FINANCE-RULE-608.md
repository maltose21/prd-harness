---
schema_version: 1
id: FINANCE-RULE-608
type: business-rule
title: CN3 分摊计算归属（谁算vs谁执行）
domain: finance
tags:
- CN3
- 分摊计算归属
- 谁算vs谁执行
- 多权益分摊由谁计算
- 积分商城是透传还是自己算
- 算完调哪个系统执行扣减
- finance
- finance-factor-CN3
summary: 多权益分摊由谁计算？积分商城是透传还是自己算？算完调哪个系统执行扣减？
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
  legacy_id: finance-factor-CN3
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 105
  legacy_end_line: 105
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 多权益分摊由谁计算？积分商城是透传还是自己算？算完调哪个系统执行扣减？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN3 分摊计算归属（谁算vs谁执行）

## 定义
多权益分摊由谁计算？积分商城是透传还是自己算？算完调哪个系统执行扣减？

## 结构
| CN3 | 分摊计算归属（谁算vs谁执行） | 多权益分摊由谁计算？积分商城是透传还是自己算？算完调哪个系统执行扣减？ | 分摊逻辑落点不清/重复计算 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |

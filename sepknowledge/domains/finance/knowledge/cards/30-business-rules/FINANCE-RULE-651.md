---
schema_version: 1
id: FINANCE-RULE-651
type: business-rule
title: INT2 超时/重试/熔断
domain: finance
tags:
- INT2
- 超时
- 重试
- 熔断外部调用超时阈值多少
- 重试几次
- 退避策略
- 连续失败是否熔断
- finance
summary: 外部调用超时阈值多少？重试几次、退避策略？连续失败是否熔断？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-INT2
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 257
  legacy_end_line: 257
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
  conclusion: 外部调用超时阈值多少？重试几次、退避策略？连续失败是否熔断？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# INT2 超时/重试/熔断

## 定义
外部调用超时阈值多少？重试几次、退避策略？连续失败是否熔断？

## 结构
| INT2 | 超时/重试/熔断 | 外部调用超时阈值多少？重试几次、退避策略？连续失败是否熔断？ | 外部慢→本系统线程池被拖垮，雪崩 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★` |

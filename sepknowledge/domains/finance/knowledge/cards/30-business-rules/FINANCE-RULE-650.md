---
schema_version: 1
id: FINANCE-RULE-650
type: business-rule
title: INT1 对外调用幂等键
domain: finance
tags:
- INT1
- 对外调用幂等键对外部系统的写调用
- 下单
- 扣款
- 发货
- 追加库存
- 用什么幂等键防重复
- finance
summary: 对外部系统的写调用（下单/扣款/发货/追加库存）用什么幂等键防重复？外部重投/本系统重试时如何保证只生效一次？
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
  legacy_id: finance-factor-INT1
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 256
  legacy_end_line: 256
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
  conclusion: 对外部系统的写调用（下单/扣款/发货/追加库存）用什么幂等键防重复？外部重投/本系统重试时如何保证只生效一次？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# INT1 对外调用幂等键

## 定义
对外部系统的写调用（下单/扣款/发货/追加库存）用什么幂等键防重复？外部重投/本系统重试时如何保证只生效一次？

## 结构
| INT1 | 对外调用幂等键 | 对外部系统的写调用（下单/扣款/发货/追加库存）用什么幂等键防重复？外部重投/本系统重试时如何保证只生效一次？ | 外部系统重复扣款/重复发货，资损 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★` |

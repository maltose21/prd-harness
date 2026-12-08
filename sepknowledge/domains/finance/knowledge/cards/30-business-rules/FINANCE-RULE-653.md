---
schema_version: 1
id: FINANCE-RULE-653
type: business-rule
title: INT4 回调验签/去重/乱序
domain: finance
tags:
- INT4
- 回调验签
- 去重
- 乱序接收外部回调是否验签防伪造
- 去重防重放
- 处理乱序
- 旧状态回调覆盖新状态
- finance
summary: 接收外部回调是否验签防伪造？去重防重放？处理乱序（旧状态回调覆盖新状态）？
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
  legacy_id: finance-factor-INT4
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 259
  legacy_end_line: 259
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
  conclusion: 接收外部回调是否验签防伪造？去重防重放？处理乱序（旧状态回调覆盖新状态）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# INT4 回调验签/去重/乱序

## 定义
接收外部回调是否验签防伪造？去重防重放？处理乱序（旧状态回调覆盖新状态）？

## 结构
| INT4 | 回调验签/去重/乱序 | 接收外部回调是否验签防伪造？去重防重放？处理乱序（旧状态回调覆盖新状态）？ | 伪造回调骗过发货/旧状态覆盖新状态 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★` |

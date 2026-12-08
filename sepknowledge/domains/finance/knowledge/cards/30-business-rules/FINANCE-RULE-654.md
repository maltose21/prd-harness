---
schema_version: 1
id: FINANCE-RULE-654
type: business-rule
title: INT5 跨系统对账
domain: finance
tags:
- INT5
- 跨系统对账与外部系统的数据一致性怎么对
- 定时对账
- 差异处理
- 以谁为准
- finance
- finance-factor-INT5
summary: 与外部系统的数据一致性怎么对（定时对账/差异处理/以谁为准）？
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
  legacy_id: finance-factor-INT5
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 260
  legacy_end_line: 260
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
  conclusion: 与外部系统的数据一致性怎么对（定时对账/差异处理/以谁为准）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# INT5 跨系统对账

## 定义
与外部系统的数据一致性怎么对（定时对账/差异处理/以谁为准）？

## 结构
| INT5 | 跨系统对账 | 与外部系统的数据一致性怎么对（定时对账/差异处理/以谁为准）？ | 钱货不一致（本系统认成功、外部认失败） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★` |

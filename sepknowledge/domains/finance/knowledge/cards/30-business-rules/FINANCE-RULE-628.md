---
schema_version: 1
id: FINANCE-RULE-628
type: business-rule
title: LIM1 限购维度
domain: finance
tags:
- LIM1
- 限购维度按什么维度限
- pin
- 账号
- 商品
- 活动
- 还是组合
- finance
summary: 按什么维度限——pin/账号、商品、活动、还是组合？日限/月限/活动期总限/永久限？多维度叠加时如何取交集？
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
  legacy_id: finance-factor-LIM1
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 189
  legacy_end_line: 189
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  conclusion: 按什么维度限——pin/账号、商品、活动、还是组合？日限/月限/活动期总限/永久限？多维度叠加时如何取交集？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# LIM1 限购维度

## 定义
按什么维度限——pin/账号、商品、活动、还是组合？日限/月限/活动期总限/永久限？多维度叠加时如何取交集？

## 结构
| LIM1 | 限购维度 | 按什么维度限——pin/账号、商品、活动、还是组合？日限/月限/活动期总限/永久限？多维度叠加时如何取交集？ | 限购口径不清，超兑或误拦 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★` |

---
schema_version: 1
id: FINANCE-RULE-630
type: business-rule
title: LIM3 跨活动/跨商品共享
domain: finance
tags:
- LIM3
- 跨活动
- 跨商品共享限购额度是单活动独立
- 还是多活动
- 多商品共享一个池
- 共享时如何分配与扣减
- finance
- finance-factor-LIM3
summary: 限购额度是单活动独立，还是多活动/多商品共享一个池？共享时如何分配与扣减？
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
  legacy_id: finance-factor-LIM3
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 191
  legacy_end_line: 191
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  conclusion: 限购额度是单活动独立，还是多活动/多商品共享一个池？共享时如何分配与扣减？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# LIM3 跨活动/跨商品共享

## 定义
限购额度是单活动独立，还是多活动/多商品共享一个池？共享时如何分配与扣减？

## 结构
| LIM3 | 跨活动/跨商品共享 | 限购额度是单活动独立，还是多活动/多商品共享一个池？共享时如何分配与扣减？ | 共享额度被某活动占满拖累其他 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★` |

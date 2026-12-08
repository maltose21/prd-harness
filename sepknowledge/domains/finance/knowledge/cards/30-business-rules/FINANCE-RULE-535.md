---
schema_version: 1
id: FINANCE-RULE-535
type: business-rule
title: 支付链接生成失败不影响兑换单成功
domain: finance
tags:
- 支付链接生成失败不影响兑换单成功
- finance
- finance-LR-003
summary: 支付链接生成失败不影响兑换单成功
confidence: tentative
source_refs:
- domains/finance/knowledge/learned-rules.md#learned-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-LR-003
  legacy_type: learned
  legacy_path: domains/finance/knowledge/learned-rules.md
  legacy_line: 47
  legacy_end_line: 55
  last_verified_basis: legacy_index_generated_at
  rule_type: learned
  trigger: learned-rules
  conclusion: 支付链接生成失败不影响兑换单成功
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 支付链接生成失败不影响兑换单成功

## 定义
支付链接生成失败不影响兑换单成功

## 结构
##### LR-003: 支付链接生成失败不影响兑换单成功
- **规则**：需支付的兑换单（ERP订单类型），支付链接生成异常不影响兑换单本身的成功状态，用户可从详情页重新发起支付
- **来源**：代码分析 R021 + fin-point-mall ExchangeOrderDomainService.submitExchange，2026-06-09
- **适用场景**：涉及支付流程、兑换状态流转的需求
- **置信度**：weak（代码验证，待PM确认产品意图）
- **最后引用**：2026-06-12

#### 积分商城 — 历史兼容

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/learned-rules.md#learned-rules` |

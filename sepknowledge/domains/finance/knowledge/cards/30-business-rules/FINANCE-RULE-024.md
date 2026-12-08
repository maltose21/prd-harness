---
schema_version: 1
id: FINANCE-RULE-024
type: business-rule
title: 兑换请求必须幂等
domain: finance
tags:
- 兑换请求必须幂等
- 防止重复扣积分
- 网络重试
- 用户重复点击等场景会产生重复请求
- finance
- ExchangeOrderDomainService.submitExchange
- finance-C1
summary: 相同 requestId 的重复请求必须返回已有兑换单，不得重复创建；防止重复扣积分。网络重试、用户重复点击等场景会产生重复请求
confidence: tentative
source_refs:
- domains/finance/knowledge/constitution.md#constitution
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-C1
  legacy_type: principle
  legacy_path: domains/finance/knowledge/constitution.md
  legacy_line: 7
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderDomainService.submitExchange
  rule_type: principle
  trigger: constitution
  conclusion: 相同 requestId 的重复请求必须返回已有兑换单，不得重复创建；防止重复扣积分。网络重试、用户重复点击等场景会产生重复请求
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换请求必须幂等

## 定义
相同 requestId 的重复请求必须返回已有兑换单，不得重复创建；防止重复扣积分。网络重试、用户重复点击等场景会产生重复请求

## 结构
##### C1: 兑换请求必须幂等
- **规则**：相同 requestId 的重复请求必须返回已有兑换单，不得重复创建
- **Why**：防止重复扣积分。网络重试、用户重复点击等场景会产生重复请求
- **来源**：[from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange 幂等校验逻辑

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/constitution.md#constitution` |

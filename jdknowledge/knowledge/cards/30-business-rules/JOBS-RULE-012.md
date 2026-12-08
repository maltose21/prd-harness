---
schema_version: 1
id: JOBS-RULE-012
type: business-rule
title: 月度京豆统计由MQ消息驱动并以pin+transactionCod…
domain: jobs
tags:
- 月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键
- 重复消息应幂等处理
- 余额
- 台账
- 明细
- 流水
- 查询
- 过期
summary: 月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R009
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanMonthMqListener.onMessage
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: rule
  trigger: TRD-批次5-jbeanAccount
  conclusion: 月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 月度京豆统计由MQ消息驱动并以pin+transactionCod…

## 定义
月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理

## 结构
- [jbeanAccount-R009] `JingBeanMonthMqListener.onMessage`:月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanMonthMqListener.onMessage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount` |

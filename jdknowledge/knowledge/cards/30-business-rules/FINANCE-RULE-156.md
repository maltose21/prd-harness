---
schema_version: 1
id: FINANCE-RULE-156
type: business-rule
title: 营销豆逆向先写异步退单任务，遇到transactionCode唯一…
domain: finance
tags:
- 营销豆逆向先写异步退单任务
- 遇到transactionCode唯一冲突返回重复交易
- 避免重复退款扩大资损
- 回滚
- 冲正
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R023
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 42
  legacy_end_line: 42
  last_verified_basis: legacy_last_verified
  code_anchor: ChargeBackServiceImpl.reverseChargeback
  source: TRD-批次5
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次5-marketingbeans
  conclusion: 营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 营销豆逆向先写异步退单任务，遇到transactionCode唯一…

## 定义
营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损

## 结构
- [marketingbeans-R023] `ChargeBackServiceImpl.reverseChargeback`:营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损(来源:TRD-2025-Q1-26-死锁问题上线方案,代码已验证ChargeBackServiceImpl.reverseChargeback,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans` |

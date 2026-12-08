---
schema_version: 1
id: FINANCE-RULE-138
type: business-rule
title: 新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水…
domain: finance
tags:
- 新版异步退款任务先计算退豆结果
- 再批量更新营销豆明细、插入退还流水和过期流水
- 不能把退款任务描述成只改单条流水
- 回滚
- 冲正
- 逆向
- 退京豆
- 退款扣豆回滚
summary: 新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R007
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_last_verified
  code_anchor: SingleRefundTaskNewServiceImpl.doRefundTaskHandle
  source: TRD-批次3
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次3-marketingbeans
  conclusion: 新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水…

## 定义
新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水

## 结构
- [marketingbeans-R007] `SingleRefundTaskNewServiceImpl.doRefundTaskHandle`：新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleRefundTaskNewServiceImpl.doRefundTaskHandle,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |

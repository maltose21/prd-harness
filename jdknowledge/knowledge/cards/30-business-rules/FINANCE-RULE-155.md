---
schema_version: 1
id: FINANCE-RULE-155
type: business-rule
title: 营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水…
domain: finance
tags:
- 营销豆过期任务按pin/date处理单用户过期批次
- 并生成扣减流水和过期任务结果
- 不能把过期视为纯查询
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询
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
  legacy_id: marketingbeans-R022
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_last_verified
  code_anchor: SingleExpireTaskServiceImpl.singleExpireHandle
  source: TRD-批次5
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次5-marketingbeans
  conclusion: 营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水…

## 定义
营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询

## 结构
- [marketingbeans-R022] `SingleExpireTaskServiceImpl.singleExpireHandle`:营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询(来源:TRD-2025-Q2-28-过期worker,代码已验证SingleExpireTaskServiceImpl.singleExpireHandle,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans` |

---
schema_version: 1
id: SEP-RULE-045
type: business-rule
title: B-NS-10 新批次有发放原因时同时作为 memo 和 user…
domain: finance
tags:
- B-NS-10
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 新批次有发放原因时同时作为 memo 和 userVisibleInfo，userVisible=1；无原因回退活动名，活动名最长40字。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L164-L164
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-10
  repo: newsoa.jpos
  commit:
  - a2f15a5f
  - f79b0730
  - f1af7d81
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新批次有发放原因时同时作为 memo 和 userVisibleInfo，userVisible=1；无原因回退活动名，活动名最长40字。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-10
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:263-296
gaps:
- 动作
---

# B-NS-10 新批次有发放原因时同时作为 memo 和 user…

## 定义
新批次有发放原因时同时作为 memo 和 userVisibleInfo，userVisible=1；无原因回退活动名，活动名最长40字。

## 结构
新批次有发放原因时同时作为 memo 和 userVisibleInfo，userVisible=1；无原因回退活动名，活动名最长40字。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L164-L164` |

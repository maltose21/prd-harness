---
schema_version: 1
id: FINANCE-RULE-124
type: business-rule
title: jingbean-core · common-risks · TR…（2）
domain: finance
tags:
- common-risks
- TRD-批次5-jingbean-core
- finance
- jingbean-core:common-risks#TRD-批次5-jingbean-core
summary: '[TRD-批次5-jingbean-core] - TRD-2025-Q2-35按非唯一索引更新会产生间隙锁，多个积分类型并发更新同一pin/date/statType时会增加死锁概率。 - TRD-2026-H1-12外部权益系统不支持幂等且返回1004时，如果仍判定为失败，会造成过期退MQ持续积压和到账延迟。
  -…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/common-risks.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:common-risks#TRD-批次5-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/common-risks.md
  legacy_line: 25
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次5-jingbean-core
  conclusion: '[TRD-批次5-jingbean-core] - TRD-2025-Q2-35按非唯一索引更新会产生间隙锁，多个积分类型并发更新同一pin/date/statType时会增加死锁概率。 - TRD-2026-H1-12外部权益系统不支持幂等且返回1004时，如果仍判定为失败，会造成过期退MQ持续积压和到账延迟。
    -…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · common-risks · TR…（2）

## 定义
[TRD-批次5-jingbean-core] - TRD-2025-Q2-35按非唯一索引更新会产生间隙锁，多个积分类型并发更新同一pin/date/statType时会增加死锁概率。 - TRD-2026-H1-12外部权益系统不支持幂等且返回1004时，如果仍判定为失败，会造成过期退MQ持续积压和到账延迟。 -…

## 结构
#### [TRD-批次5-jingbean-core]

- TRD-2025-Q2-35按非唯一索引更新会产生间隙锁，多个积分类型并发更新同一pin/date/statType时会增加死锁概率。
- TRD-2026-H1-12外部权益系统不支持幂等且返回1004时，如果仍判定为失败，会造成过期退MQ持续积压和到账延迟。
- TRD-2025-Q1-10应急预案提到`updateTransLog`但当前jingbean-core源码未定位该方法，PRD不得把它写成已存在接口。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/common-risks.md#TRD-批次5-jingbean-core` |

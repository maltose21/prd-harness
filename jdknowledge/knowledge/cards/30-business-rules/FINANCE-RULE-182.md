---
schema_version: 1
id: FINANCE-RULE-182
type: business-rule
title: marketingbeans · data-model · TRD…（2）
domain: finance
tags:
- data-model
- TRD-批次4-marketingbeans
- finance
- marketingbeans:data-model#TRD-批次4-marketingbeans
summary: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04数据事实：marketing detail task是扣豆时写入、worker处理后物理删除的任务表，日常数据量应保持很小。 - TRD-2025-Q1-04数据事实：user
  statistics 00xx是用户用豆统计旁路表，日/月…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/data-model.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:data-model#TRD-批次4-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/data-model.md
  legacy_line: 25
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次4-marketingbeans
  conclusion: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04数据事实：marketing detail task是扣豆时写入、worker处理后物理删除的任务表，日常数据量应保持很小。 - TRD-2025-Q1-04数据事实：user
    statistics 00xx是用户用豆统计旁路表，日/月…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · data-model · TRD…（2）

## 定义
[TRD-批次4-marketingbeans] - TRD-2025-Q1-04数据事实：marketing detail task是扣豆时写入、worker处理后物理删除的任务表，日常数据量应保持很小。 - TRD-2025-Q1-04数据事实：user statistics 00xx是用户用豆统计旁路表，日/月…

## 结构
#### [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04数据事实：marketing_detail_task是扣豆时写入、worker处理后物理删除的任务表，日常数据量应保持很小。
- TRD-2025-Q1-04数据事实：user_statistics_00xx是用户用豆统计旁路表，日/月统计更新出现死锁时不等于主扣豆任务表失败。
- TRD-2025-Q4数据事实：marketing_bean_0006.balance在并发保护SQL中可能被CASE写入非法哨兵以触发回滚，不能被当成正常业务字段值。
- TRD-2026-H2-20数据事实：marketing_bean与marketing_bean_detail当前库保留窗口从13个月缩到12个月，历史库marketing_bean_back和marketing_bean_detail_back只写不删。
- TRD-2026-H2-20数据事实：迁移判定字段是marketing_bean.end_time，放量手册明确不是create_time。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/data-model.md#TRD-批次4-marketingbeans` |

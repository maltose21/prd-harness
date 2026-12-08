---
schema_version: 1
id: SEP-RULE-032
type: business-rule
title: B-NA-08 新增批次/活动明细、统计、失败名单和全量导出；必须…
domain: finance
tags:
- B-NA-08
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 新增批次/活动明细、统计、失败名单和全量导出；必须带 activityId 并校验归属，默认10/页、最大100、offset默认1万；导出500游标读取，同 PIN 多行不合并。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L137-L137
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-08
  repo: newadmin.jpos
  commit:
  - 506bf734
  - 6925df02
  - 2798623b
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增批次/活动明细、统计、失败名单和全量导出；必须带 activityId 并校验归属，默认10/页、最大100、offset默认1万；导出500游标读取，同 PIN 多行不合并。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-08
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/TargetIssueActionApi.java:54-197
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/TargetIssueActionApi.java:261-348
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:60-86
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:107-118
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:167-225
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:230-283
gaps:
- 动作
---

# B-NA-08 新增批次/活动明细、统计、失败名单和全量导出；必须…

## 定义
新增批次/活动明细、统计、失败名单和全量导出；必须带 activityId 并校验归属，默认10/页、最大100、offset默认1万；导出500游标读取，同 PIN 多行不合并。

## 结构
新增批次/活动明细、统计、失败名单和全量导出；必须带 activityId 并校验归属，默认10/页、最大100、offset默认1万；导出500游标读取，同 PIN 多行不合并。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L137-L137` |

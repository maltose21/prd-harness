---
schema_version: 1
id: FINANCE-RULE-229
type: business-rule
title: newadmin.jpos · common-risks · 代码…
domain: finance
tags:
- common-risks
- 代码同步2026-12-08-newadmin.jpos
- finance
- newadmin.jpos:common-risks#代码同步2026-12-08-newadmin.jpos
summary: '[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R030] TargetIssueSubmitTokenHelper.tryAcquire ：定向发豆三层提交防重：submitToken
  通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-clos…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/common-risks.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:common-risks#代码同步2026-12-08-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/common-risks.md
  legacy_line: 25
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  rule_type: section
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: '[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R030] TargetIssueSubmitTokenHelper.tryAcquire ：定向发豆三层提交防重：submitToken
    通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-clos…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · common-risks · 代码…

## 定义
[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R030] TargetIssueSubmitTokenHelper.tryAcquire ：定向发豆三层提交防重：submitToken 通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-clos…

## 结构
#### [代码同步2026-12-08-newadmin.jpos]

- [newadmin.jpos-R030] `TargetIssueSubmitTokenHelper.tryAcquire`：定向发豆三层提交防重：submitToken 通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-closed；applyNo=JS-yyyyMMdd-5 位日序列、序列异常即拒；活动锁默认 10s、抢锁失败即拒、释放前比对 value。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueSubmitTokenHelper.java:55#TargetIssueSubmitTokenHelper.tryAcquire；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueApplyNoGenerator.java:45#TargetIssueApplyNoGenerator.generate；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueActivityLockHelper.java:52#TargetIssueActivityLockHelper.tryLock/unlock,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/common-risks.md#代码同步2026-12-08-newadmin.jpos` |

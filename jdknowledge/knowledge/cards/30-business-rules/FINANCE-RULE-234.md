---
schema_version: 1
id: FINANCE-RULE-234
type: business-rule
title: newadmin.jpos · data-model · 代码同步…
domain: finance
tags:
- data-model
- 代码同步2026-12-08-newadmin.jpos
- finance
- newadmin.jpos:data-model#代码同步2026-12-08-newadmin.jpos
summary: '[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R031] ETargetIssueApplyStatus ：定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3 已完成/4
  已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/data-model.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:data-model#代码同步2026-12-08-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/data-model.md
  legacy_line: 26
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  rule_type: section
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: '[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R031] ETargetIssueApplyStatus ：定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3
    已完成/4 已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · data-model · 代码同步…

## 定义
[代码同步2026-12-08-newadmin.jpos] - [newadmin.jpos-R031] ETargetIssueApplyStatus ：定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3 已完成/4 已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责…

## 结构
#### [代码同步2026-12-08-newadmin.jpos]

- [newadmin.jpos-R031] `ETargetIssueApplyStatus`：定向发豆批次状态为 0 待审批/1 待执行/2 执行中/3 已完成/4 已终止，0/1/2 属在途；明细状态为 0 待发放/1 成功/2 失败。admin 负责申请与名单写入，执行状态和发放结果由 newsoa.jpos 回写。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueApplyStatus.java:27#ETargetIssueApplyStatus；newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueDetailStatus.java:17#ETargetIssueDetailStatus,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/data-model.md#代码同步2026-12-08-newadmin.jpos` |

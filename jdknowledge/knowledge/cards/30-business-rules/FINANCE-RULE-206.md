---
schema_version: 1
id: FINANCE-RULE-206
type: business-rule
title: 发豆/豆池阈值调整走独立审批，审批中不可再修改
domain: finance
tags:
- 发豆/豆池阈值调整走独立审批
- 审批中不可再修改
- 预算
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 发豆阈值与豆池预警阈值调整均走独立审批——活动须存在且当前不在审批中才允许发起，变更后活动审计状态置为审批中并走joysky阈值类独立流程，审批通过前新旧阈值并存（提交值与旧值同时上送）；PRD中阈值调整需求需写明审批中不可再次修改与状态流转
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R018
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityActionApi.updateIssueAudit
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 发豆阈值与豆池预警阈值调整均走独立审批——活动须存在且当前不在审批中才允许发起，变更后活动审计状态置为审批中并走joysky阈值类独立流程，审批通过前新旧阈值并存（提交值与旧值同时上送）；PRD中阈值调整需求需写明审批中不可再次修改与状态流转
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 发豆/豆池阈值调整走独立审批，审批中不可再修改

## 定义
发豆阈值与豆池预警阈值调整均走独立审批——活动须存在且当前不在审批中才允许发起，变更后活动审计状态置为审批中并走joysky阈值类独立流程，审批通过前新旧阈值并存（提交值与旧值同时上送）；PRD中阈值调整需求需写明审批中不可再次修改与状态流转

## 结构
- [newadmin.jpos-R018] `ActivityActionApi.updateIssueAudit`：发豆阈值与豆池预警阈值调整均走独立审批——活动须存在且当前不在审批中才允许发起，变更后活动审计状态置为审批中并走joysky阈值类独立流程，审批通过前新旧阈值并存（提交值与旧值同时上送）；PRD中阈值调整需求需写明审批中不可再次修改与状态流转(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |

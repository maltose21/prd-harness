---
schema_version: 1
id: FINANCE-RULE-214
type: business-rule
title: 风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路…
domain: finance
tags:
- 风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList
- 新增/增删关联与审批人写入使用事务
- 编辑按新旧部门差集同步。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R025
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 45
  legacy_end_line: 45
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路…

## 定义
风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。

## 结构
- [newadmin.jpos-R025] `ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval`：风控审批人管理新增审批部门、用户状态和到期日；新增/编辑时按部门路径匹配活动申请人并维护 riskErpList，新增/增删关联与审批人写入使用事务，编辑按新旧部门差集同步。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:213#ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |

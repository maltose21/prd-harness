---
schema_version: 1
id: BUDGET-RULE-021
type: business-rule
title: jingbean erp · data-model · 代码同步2…
domain: budget
tags:
- data-model
- 代码同步2026-12-08-jingbean_erp
- budget
- jingbean_erp:data-model#代码同步2026-12-08-jingbean_erp
summary: '[代码同步2026-12-08-jingbean erp] - [jingbean erp-R012] ModifyBusinessAccountsReq.erpDept ：业务账户修改请求新增 erpDept（部门串）并映射到
  BusinessAccount；BusinessAccounts 插入列和动态更新均支持…'
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/data-model.md#代码同步2026-12-08-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp:data-model#代码同步2026-12-08-jingbean_erp
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/data-model.md
  legacy_line: 25
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean_erp
  rule_type: section
  trigger: 代码同步2026-12-08-jingbean_erp
  conclusion: '[代码同步2026-12-08-jingbean erp] - [jingbean erp-R012] ModifyBusinessAccountsReq.erpDept ：业务账户修改请求新增 erpDept（部门串）并映射到
    BusinessAccount；BusinessAccounts 插入列和动态更新均支持…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · data-model · 代码同步2…

## 定义
[代码同步2026-12-08-jingbean erp] - [jingbean erp-R012] ModifyBusinessAccountsReq.erpDept ：业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持…

## 结构
#### [代码同步2026-12-08-jingbean_erp]

- [jingbean_erp-R012] `ModifyBusinessAccountsReq.erpDept`：业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:518a08920beffbbaa99c23bc6e8f518d92e22084;代码证据:jingbean_erp:jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:67#ModifyBusinessAccountsReq.erpDept；jingbean_erp:jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:438#JingbeanManagerServiceImpl 修改业务账户；jingbean_erp:jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174#BusinessAccount.xml,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/data-model.md#代码同步2026-12-08-jingbean_erp` |

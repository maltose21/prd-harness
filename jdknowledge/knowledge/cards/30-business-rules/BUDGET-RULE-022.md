---
schema_version: 1
id: BUDGET-RULE-022
type: business-rule
title: 业务账户修改请求新增 erpDept（部门串）并映射到 Busin…
domain: budget
tags:
- 业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept
- 非空时才 UPDATE 该列。
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。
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
  legacy_id: jingbean_erp-R012
  legacy_type: rule
  legacy_path: applications/jingbean_erp/system_facts/data-model.md
  legacy_line: 27
  legacy_end_line: 27
  last_verified_basis: legacy_last_verified
  code_anchor: ModifyBusinessAccountsReq.erpDept
  source: code
  repo: jingbean_erp
  rule_type: rule
  trigger: 代码同步2026-12-08-jingbean_erp
  conclusion: 业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 业务账户修改请求新增 erpDept（部门串）并映射到 Busin…

## 定义
业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。

## 结构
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

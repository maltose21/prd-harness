---
schema_version: 1
id: SEP-RULE-023
type: business-rule
title: B-ERP-01 ModifyBusinessAccountsRe…
domain: finance
tags:
- B-ERP-01
- jingbean_erp
- business-rule
- 代码同步
- finance
summary: ModifyBusinessAccountsReq 新增 erpDept；创建插入 ErpDept、修改按非空更新，service 全链路透传。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jingbean_erp.md#L13-L13
- domains/finance/knowledge/architecture/code-context/jifen-soa.md#L197-L197
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L151-L151
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-ERP-01
  repo: jingbean_erp
  commit:
  - d59bed7
  - c9294fa
  - 518a089
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: ModifyBusinessAccountsReq 新增 erpDept；创建插入 ErpDept、修改按非空更新，service 全链路透传。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-ERP-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jingbean_erp/jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:64-68
- jingbean_erp/jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:149-154
- jingbean_erp/jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:432-440
- jingbean_erp/jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174-178
- jingbean_erp/jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:232-234
gaps:
- 动作
---

# B-ERP-01 ModifyBusinessAccountsRe…

## 定义
ModifyBusinessAccountsReq 新增 erpDept；创建插入 ErpDept、修改按非空更新，service 全链路透传。

## 结构
ModifyBusinessAccountsReq 新增 erpDept；创建插入 ErpDept、修改按非空更新，service 全链路透传。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jingbean_erp.md#L13-L13` |

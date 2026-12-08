---
schema_version: 1
id: SEP-RULE-034
type: business-rule
title: B-NA-10 主池和营销豆关联副池均同步申请人、一二级部门及 E…
domain: finance
tags:
- B-NA-10
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 主池和营销豆关联副池均同步申请人、一二级部门及 ErpDept；ErpDept 三级拼接、50字降级，任一池失败触发重试拉平。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L145-L145
- domains/finance/knowledge/architecture/code-context/jingbean_erp.md#L18-L18
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-10
  repo: newadmin.jpos
  commit:
  - 31f1b6f1
  - 6efcde7e
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 主池和营销豆关联副池均同步申请人、一二级部门及 ErpDept；ErpDept 三级拼接、50字降级，任一池失败触发重试拉平。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-10
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:907-997
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:1024-1041
gaps:
- 动作
---

# B-NA-10 主池和营销豆关联副池均同步申请人、一二级部门及 E…

## 定义
主池和营销豆关联副池均同步申请人、一二级部门及 ErpDept；ErpDept 三级拼接、50字降级，任一池失败触发重试拉平。

## 结构
主池和营销豆关联副池均同步申请人、一二级部门及 ErpDept；ErpDept 三级拼接、50字降级，任一池失败触发重试拉平。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L145-L145` |

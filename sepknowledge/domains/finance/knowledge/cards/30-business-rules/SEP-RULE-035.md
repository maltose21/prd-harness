---
schema_version: 1
id: SEP-RULE-035
type: business-rule
title: B-NA-11 按拼接后 Java 字符大于100拒绝，使用下一活…
domain: finance
tags:
- B-NA-11
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 按拼接后 Java 字符大于100拒绝，使用下一活动 ID+PIN+备注；备注还按单字段50字节、两列合计默认100字节校验。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L148-L148
- domains/finance/knowledge/architecture/code-context/marketingbeans.md#L123-L123
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-11
  repo: newadmin.jpos
  commit:
  - f765dd76
  - 8ee831ad
  - c36358c4
  - 2798623b
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 按拼接后 Java 字符大于100拒绝，使用下一活动 ID+PIN+备注；备注还按单字段50字节、两列合计默认100字节校验。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-11
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:19-56
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299-325
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/util/ExcelPOIEventModel.java:377-405
gaps:
- 动作
---

# B-NA-11 按拼接后 Java 字符大于100拒绝，使用下一活…

## 定义
按拼接后 Java 字符大于100拒绝，使用下一活动 ID+PIN+备注；备注还按单字段50字节、两列合计默认100字节校验。

## 结构
按拼接后 Java 字符大于100拒绝，使用下一活动 ID+PIN+备注；备注还按单字段50字节、两列合计默认100字节校验。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L148-L148` |

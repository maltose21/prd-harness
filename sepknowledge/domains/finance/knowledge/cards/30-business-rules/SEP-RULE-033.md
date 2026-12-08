---
schema_version: 1
id: SEP-RULE-033
type: business-rule
title: B-NA-09 新增屏蔽用豆（三级类目/商品标识/POP店铺）和返…
domain: finance
tags:
- B-NA-09
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 新增屏蔽用豆（三级类目/商品标识/POP店铺）和返豆（二级类目/SKU文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L140-L140
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-09
  repo: newadmin.jpos
  commit:
  - fe09b8e1
  - fe1318f0
  - 45297fb3
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增屏蔽用豆（三级类目/商品标识/POP店铺）和返豆（二级类目/SKU文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-09
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:139-244
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:301-395
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/ShieldBeanUseApplyJoySkyImpl.java:44-95
gaps:
- 动作
---

# B-NA-09 新增屏蔽用豆（三级类目/商品标识/POP店铺）和返…

## 定义
新增屏蔽用豆（三级类目/商品标识/POP店铺）和返豆（二级类目/SKU文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件。

## 结构
新增屏蔽用豆（三级类目/商品标识/POP店铺）和返豆（二级类目/SKU文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L140-L140` |

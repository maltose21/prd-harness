---
schema_version: 1
id: FINANCE-RULE-224
type: business-rule
title: 新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单…
domain: finance
tags:
- 新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填
- 维度关键字段必填
- 同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。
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
  legacy_id: newadmin.jpos-R038
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 55
  legacy_end_line: 55
  last_verified_basis: legacy_last_verified
  code_anchor: ShieldActionApi.shieldBeanReturnApplyParamVerification
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单…

## 定义
新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。

## 结构
- [newadmin.jpos-R038] `ShieldActionApi.shieldBeanReturnApplyParamVerification`：新增屏蔽返豆 JoySky 申请：支持二级类目、SKU 文件、订单类型+sendPayMap；原因与审批邮件附件必填，维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量只证明申请/日志链路。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:327#ShieldActionApi.shieldBeanReturnApplyParamVerification；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:94#ShieldApprovalLogServiceImpl.shieldBeanReturnApply,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |

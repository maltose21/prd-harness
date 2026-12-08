---
schema_version: 1
id: FINANCE-RULE-223
type: business-rule
title: 新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP…
domain: finance
tags:
- 新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填
- 同一申请人同类型有审批中申请即拒；本增量落申请与审批日志
- 不据此推断屏蔽执行已落地。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。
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
  legacy_id: newadmin.jpos-R037
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 54
  legacy_end_line: 54
  last_verified_basis: legacy_last_verified
  code_anchor: ShieldActionApi.shieldBeanUseApplyParamVerification
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP…

## 定义
新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。

## 结构
- [newadmin.jpos-R037] `ShieldActionApi.shieldBeanUseApplyParamVerification`：新增屏蔽用豆 JoySky 申请：支持三级类目、商品标识、POP 店铺三种维度；站点、渠道、原因、审批邮件附件及维度关键字段必填，同一申请人同类型有审批中申请即拒；本增量落申请与审批日志，不据此推断屏蔽执行已落地。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:166#ShieldActionApi.shieldBeanUseApplyParamVerification；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:57#ShieldApprovalLogServiceImpl.shieldBeanUseApply,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |

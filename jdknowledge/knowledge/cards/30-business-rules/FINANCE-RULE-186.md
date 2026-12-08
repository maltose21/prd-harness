---
schema_version: 1
id: FINANCE-RULE-186
type: business-rule
title: 补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 E…
domain: finance
tags:
- 补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门
- 带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。
- 预算
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 活动申请人更新后会同步财务，后台变更需求要考虑财务侧一致性；本次增量：补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R001
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityServiceImpl.updateActivityApplicantAsync
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 活动申请人更新后会同步财务，后台变更需求要考虑财务侧一致性；本次增量：补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 E…

## 定义
活动申请人更新后会同步财务，后台变更需求要考虑财务侧一致性；本次增量：补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。

## 结构
- [newadmin.jpos-R001] `ActivityServiceImpl.updateActivityApplicantAsync`：活动申请人更新后会同步财务，后台变更需求要考虑财务侧一致性；本次增量：补充：改申请人会同步主池及营销豆关联副池为同一申请人和部门，带 ErpDept 三级部门串；任一副池同步失败则本次活动申请人更新失败并回滚；无豆池则跳过财务同步。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:907#ActivityServiceImpl.updateActivityApplicantAsync,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点` |

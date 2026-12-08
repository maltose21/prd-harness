---
schema_version: 1
id: FINANCE-RULE-216
type: business-rule
title: 新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期…
domain: finance
tags:
- 新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填
- 延期结束须晚于原结束、不早于当前且单次最多一年
- 原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。
- 预算
- 成本
- ERP
- 额度
- 豆池额度
summary: 新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。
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
  legacy_id: newadmin.jpos-R027
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 47
  legacy_end_line: 47
  last_verified_basis: legacy_last_verified
  code_anchor: InterfaceActivityActionApi.delayActivityParamVerification
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期…

## 定义
新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。

## 结构
- [newadmin.jpos-R027] `InterfaceActivityActionApi.delayActivityParamVerification`：新增豆池延期申请：仅进行中且非审批中活动可发起；新旧时间必填，延期结束须晚于原结束、不早于当前且单次最多一年，原因必填；提交后写 applyEndDate、活动审批中与流程映射/日志。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/InterfaceActivityActionApi.java:700#InterfaceActivityActionApi.delayActivityParamVerification；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:2499#ActivityServiceImpl.delayActivity,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |

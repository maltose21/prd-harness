---
schema_version: 1
id: FINANCE-RULE-265
type: business-rule
title: pop-bean · business-rules · TRD-批…
domain: finance
tags:
- business-rules
- TRD-批次4-pop-bean
- finance
- pop-bean:business-rules#TRD-批次4-pop-bean
summary: '[TRD-批次4-pop-bean] - [pop-bean-R007] BeanDetailOperationImpl.calEsDetailByPlanId ：POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径(来源:TRD-2025-其他-pop大表治理,代码已验证BeanD…'
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/business-rules.md#TRD-批次4-pop-bean
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean:business-rules#TRD-批次4-pop-bean
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean
  rule_type: section
  trigger: TRD-批次4-pop-bean
  conclusion: '[TRD-批次4-pop-bean] - [pop-bean-R007] BeanDetailOperationImpl.calEsDetailByPlanId ：POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径(来源:TRD-2025-其他-pop大表治理,代码已验证BeanD…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · business-rules · TRD-批…

## 定义
[TRD-批次4-pop-bean] - [pop-bean-R007] BeanDetailOperationImpl.calEsDetailByPlanId ：POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径(来源:TRD-2025-其他-pop大表治理,代码已验证BeanD…

## 结构
#### [TRD-批次4-pop-bean]

- [pop-bean-R007] `BeanDetailOperationImpl.calEsDetailByPlanId`：POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径(来源:TRD-2025-其他-pop大表治理,代码已验证BeanDetailOperationImpl.calEsDetailByPlanId,last_verified:2026-09-06)。
- [pop-bean-R008] `BeanAction.removeDetailInEs`：历史ES流水清理前后都会发pop.delete.es.detail.waring业务告警，清理类需求需写开始/完成可观测点(来源:TRD-2025-其他-pop大表治理,代码已验证BeanAction.removeDetailInEs,last_verified:2026-09-06)。
- [pop-bean-R009] `BeanAction.removeDetailInDBByDate`：历史DB流水按日期清理时会发pop.soa.delete.db.detail.waring告警，不能与ES清理混成一个无差别任务(来源:TRD-2025-其他-pop大表治理,代码已验证BeanAction.removeDetailInDBByDate,last_verified:2026-09-06)。
- [pop-bean-R010] `BeanManagerImpl`：POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径(来源:TRD-2025-其他-pop监控治理,代码已验证BeanManagerImpl,last_verified:2026-09-06)。
- [pop-bean-R011] TRD-2026-H2-14规则：用户中心下线影响POP用户/风控依赖，本目录仅保留业务描述未代码确认，不补造核心调用链(last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/business-rules.md#TRD-批次4-pop-bean` |

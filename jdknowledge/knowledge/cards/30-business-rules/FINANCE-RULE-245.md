---
schema_version: 1
id: FINANCE-RULE-245
type: business-rule
title: pop-bean-man · business-rules · T…
domain: finance
tags:
- business-rules
- TRD-批次4-pop-bean-man
- finance
- pop-bean-man:business-rules#TRD-批次4-pop-bean-man
summary: '[TRD-批次4-pop-bean-man] - [pop-bean-man-R007] DuccController ：POP管理端提供DUCC配置查看/操作入口，切DUCC需求要求预发和生产配置均可核验(来源:TRD-2025-其他-pop切ducc,代码已验证DuccController,last
  verifi…'
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/business-rules.md#TRD-批次4-pop-bean-man
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-man:business-rules#TRD-批次4-pop-bean-man
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean-man
  rule_type: section
  trigger: TRD-批次4-pop-bean-man
  conclusion: '[TRD-批次4-pop-bean-man] - [pop-bean-man-R007] DuccController ：POP管理端提供DUCC配置查看/操作入口，切DUCC需求要求预发和生产配置均可核验(来源:TRD-2025-其他-pop切ducc,代码已验证DuccController,last
    verifi…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · business-rules · T…

## 定义
[TRD-批次4-pop-bean-man] - [pop-bean-man-R007] DuccController ：POP管理端提供DUCC配置查看/操作入口，切DUCC需求要求预发和生产配置均可核验(来源:TRD-2025-其他-pop切ducc,代码已验证DuccController,last verifi…

## 结构
#### [TRD-批次4-pop-bean-man]

- [pop-bean-man-R007] `DuccController`：POP管理端提供DUCC配置查看/操作入口，切DUCC需求要求预发和生产配置均可核验(来源:TRD-2025-其他-pop切ducc,代码已验证DuccController,last_verified:2026-09-06)。
- [pop-bean-man-R008] `BeanPlanController`：POP大表治理涉及计划维度发豆统计和清理入口，管理端PRD需区分计划查询与核心发豆执行(来源:TRD-2025-其他-pop大表治理,代码已验证BeanPlanController,last_verified:2026-09-06)。
- [pop-bean-man-R009] `BeanMqController`：POP监控治理需保留MQ相关人工查看/处置入口，不能只依赖核心侧自动告警(来源:TRD-2025-其他-pop监控治理,代码已验证BeanMqController,last_verified:2026-09-06)。
- [pop-bean-man-R010] `JsfServerCallLimitController`：管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径(来源:TRD-2025-其他-pop监控治理,代码已验证JsfServerCallLimitController,last_verified:2026-09-06)。
- [pop-bean-man-R011] TRD-2026-H2-14规则：用户中心老接口治理需在管理端暴露依赖排查结论，并以业务描述未代码确认方式进入PRD事实(last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/business-rules.md#TRD-批次4-pop-bean-man` |

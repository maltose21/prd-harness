---
schema_version: 1
id: FINANCE-RULE-256
type: business-rule
title: pop-bean-man · data-model · TRD-批…
domain: finance
tags:
- data-model
- TRD-批次4-pop-bean-man
- finance
- pop-bean-man:data-model#TRD-批次4-pop-bean-man
summary: '[TRD-批次4-pop-bean-man] - TRD-2025-其他-pop切ducc数据事实：管理端配置页面需要展示DUCC namespace/resource与dbconfig对照，不把配置值写死在页面。 - TRD-2025-其他-pop大表治理数据事实：计划、流水、ES统计和DB统计是不同数据视角，管理…'
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/data-model.md#TRD-批次4-pop-bean-man
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-man:data-model#TRD-批次4-pop-bean-man
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean-man
  rule_type: section
  trigger: TRD-批次4-pop-bean-man
  conclusion: '[TRD-批次4-pop-bean-man] - TRD-2025-其他-pop切ducc数据事实：管理端配置页面需要展示DUCC namespace/resource与dbconfig对照，不把配置值写死在页面。
    - TRD-2025-其他-pop大表治理数据事实：计划、流水、ES统计和DB统计是不同数据视角，管理…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · data-model · TRD-批…

## 定义
[TRD-批次4-pop-bean-man] - TRD-2025-其他-pop切ducc数据事实：管理端配置页面需要展示DUCC namespace/resource与dbconfig对照，不把配置值写死在页面。 - TRD-2025-其他-pop大表治理数据事实：计划、流水、ES统计和DB统计是不同数据视角，管理…

## 结构
#### [TRD-批次4-pop-bean-man]

- TRD-2025-其他-pop切ducc数据事实：管理端配置页面需要展示DUCC namespace/resource与dbconfig对照，不把配置值写死在页面。
- TRD-2025-其他-pop大表治理数据事实：计划、流水、ES统计和DB统计是不同数据视角，管理端筛选条件需保持一致。
- TRD-2025-其他-pop监控治理数据事实：MQ、限流、接口应用和操作记录对应管理端独立菜单/控制器。
- TRD-2026-H2-14数据事实：用户中心下线不新增POP管理端实体，主要是依赖清单和治理状态信息。
- TRD-批次4数据事实：管理端系统事实不写核心资金表结构，资金表以pop-bean核心事实为准。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/data-model.md#TRD-批次4-pop-bean-man` |

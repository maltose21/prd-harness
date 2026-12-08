---
schema_version: 1
id: FINANCE-RULE-193
type: business-rule
title: newadmin.jpos · business-rules ·…（3）
domain: finance
tags:
- business-rules
- TRD-批次4-newadmin.jpos
- finance
- newadmin.jpos:business-rules#TRD-批次4-newadmin.jpos
summary: '[TRD-批次4-newadmin.jpos] - [newadmin.jpos-R007] ActivityFileActionApi.pinExcel ：手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel
  已标记@Deprecated保留兼容），DMS重复p…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:business-rules#TRD-批次4-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: section
  trigger: TRD-批次4-newadmin.jpos
  conclusion: '[TRD-批次4-newadmin.jpos] - [newadmin.jpos-R007] ActivityFileActionApi.pinExcel ：手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel
    已标记@Deprecated保留兼容），DMS重复p…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · business-rules ·…（3）

## 定义
[TRD-批次4-newadmin.jpos] - [newadmin.jpos-R007] ActivityFileActionApi.pinExcel ：手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel 已标记@Deprecated保留兼容），DMS重复p…

## 结构
#### [TRD-批次4-newadmin.jpos]

- [newadmin.jpos-R007] `ActivityFileActionApi.pinExcel`：手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel 已标记@Deprecated保留兼容），DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合，不再统一作为无效pin返回(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证ActivityFileAction.pinExcel,last_verified:2026-11-03)。
- [newadmin.jpos-R008] `ActivityFileActionApi.validationPinListEnhance`：重复判断维度为pin+businessBill1+businessBill2；通用校验逻辑需抽出支持重复pin的分支，避免影响其他上传入口(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证ActivityFileActionApi.validationPinListEnhance（逻辑自旧Action迁移一致）,last_verified:2026-11-03)。
- [newadmin.jpos-R009] `TargetActivityActionApi.submitActivity`：活动提交保存规则明细时需对重复pin做聚合，保证同一活动规则下一个pin只保留一条规则项，重复发放豆数放入明细上下文(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证TargetActivityActionApi.submitActivity（doRepeatPin聚合，自旧Action迁移一致）,last_verified:2026-11-03)。
- [newadmin.jpos-R010] `MktActivityAction.queryMktTasks`：新增/mkt/getMktTasks按mktId查询子任务，返回taskId及一二三级费效，供接口/定向活动创建页选择(来源:TRD-2026-H1-21-京豆MKT编号,代码已验证MktActivityAction.queryMktTasks,last_verified:2026-09-06)。
- [newadmin.jpos-R011] `JingBeanJsfServiceImpl.getAuthorityByKey`：运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页面入口控制(来源:TRD-2025-Q1-24-运营平台鉴权工单,代码已验证JingBeanJsfServiceImpl.getAuthorityByKey,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos` |

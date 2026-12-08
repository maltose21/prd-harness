---
schema_version: 1
id: FINANCE-RULE-194
type: business-rule
title: 手动pin上传接口带repeatPin参数，DMS重复pin需求要…
domain: finance
tags:
- 手动pin上传接口带repeatPin参数
- DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合
- 不再统一作为无效pin返回
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel 已标记@Deprecated保留兼容），DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合，不再统一作为无效pin返回
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R007
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityFileActionApi.pinExcel
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: rule
  trigger: TRD-批次4-newadmin.jpos
  conclusion: 手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel 已标记@Deprecated保留兼容），DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合，不再统一作为无效pin返回
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 手动pin上传接口带repeatPin参数，DMS重复pin需求要…

## 定义
手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel 已标记@Deprecated保留兼容），DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合，不再统一作为无效pin返回

## 结构
- [newadmin.jpos-R007] `ActivityFileActionApi.pinExcel`：手动pin上传接口带repeatPin参数（旧接口 ActivityFileAction.pinExcel 已标记@Deprecated保留兼容），DMS重复pin需求要求在指定场景下允许同一文件重复pin进入后续聚合，不再统一作为无效pin返回(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证ActivityFileAction.pinExcel,last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos` |

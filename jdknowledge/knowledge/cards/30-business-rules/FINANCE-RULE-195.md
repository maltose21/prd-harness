---
schema_version: 1
id: FINANCE-RULE-195
type: business-rule
title: 重复判断维度为pin+businessBill1+business…
domain: finance
tags:
- 重复判断维度为pin+businessBill1+businessBill2
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 重复判断维度为pin+businessBill1+businessBill2；通用校验逻辑需抽出支持重复pin的分支，避免影响其他上传入口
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
  legacy_id: newadmin.jpos-R008
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityFileActionApi.validationPinListEnhance
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: rule
  trigger: TRD-批次4-newadmin.jpos
  conclusion: 重复判断维度为pin+businessBill1+businessBill2；通用校验逻辑需抽出支持重复pin的分支，避免影响其他上传入口
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 重复判断维度为pin+businessBill1+business…

## 定义
重复判断维度为pin+businessBill1+businessBill2；通用校验逻辑需抽出支持重复pin的分支，避免影响其他上传入口

## 结构
- [newadmin.jpos-R008] `ActivityFileActionApi.validationPinListEnhance`：重复判断维度为pin+businessBill1+businessBill2；通用校验逻辑需抽出支持重复pin的分支，避免影响其他上传入口(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证ActivityFileActionApi.validationPinListEnhance（逻辑自旧Action迁移一致）,last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos` |

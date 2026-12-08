---
schema_version: 1
id: FINANCE-RULE-201
type: business-rule
title: pin上传新接口扣除场景1000行上限独立配置，发放仍30万，重复…
domain: finance
tags:
- pin上传新接口扣除场景1000行上限独立配置
- 发放仍30万
- 重复pin按pin+流水号维度校验
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: pin包上传前后端分离新接口，扣除场景（activityType=1）下pin数量上限为独立配置jpos.deduct.maxPinNum（默认1000），发放场景仍为jpos.maxPinNum（默认30万）；允许重复pin时校验维度为pin+businessBill1+businessBill2，不允许重复时同批…
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R013
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityFileActionApi.pinExcel
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: pin包上传前后端分离新接口，扣除场景（activityType=1）下pin数量上限为独立配置jpos.deduct.maxPinNum（默认1000），发放场景仍为jpos.maxPinNum（默认30万）；允许重复pin时校验维度为pin+businessBill1+businessBill2，不允许重复时同批…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pin上传新接口扣除场景1000行上限独立配置，发放仍30万，重复…

## 定义
pin包上传前后端分离新接口，扣除场景（activityType=1）下pin数量上限为独立配置jpos.deduct.maxPinNum（默认1000），发放场景仍为jpos.maxPinNum（默认30万）；允许重复pin时校验维度为pin+businessBill1+businessBill2，不允许重复时同批…

## 结构
- [newadmin.jpos-R013] `ActivityFileActionApi.pinExcel`：pin包上传前后端分离新接口，扣除场景（activityType=1）下pin数量上限为独立配置jpos.deduct.maxPinNum（默认1000），发放场景仍为jpos.maxPinNum（默认30万）；允许重复pin时校验维度为pin+businessBill1+businessBill2，不允许重复时同批次重复pin进入非法清单；PRD中上传类需求需按场景分别写上限与重复口径(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |

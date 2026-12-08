---
schema_version: 1
id: FINANCE-RULE-209
type: business-rule
title: 定向活动提交重复pin聚合为一条规则项，明细写context固定J…
domain: finance
tags:
- 定向活动提交重复pin聚合为一条规则项
- 明细写context固定JSON
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 定向活动提交（前后端分离新接口）在允许重复pin时对规则明细按pin聚合——同一pin多条合并为一条规则项，各流水明细与豆数写入context字段（固定JSON格式repeatPinDetailList，下游解析须保持一致），避免数据库唯一键冲突与下游逐条发放漏发；单笔/总计超阈值时提交被拒；PRD中重复pin需求需…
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
  legacy_id: newadmin.jpos-R021
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  code_anchor: TargetActivityActionApi.submitActivity
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 定向活动提交（前后端分离新接口）在允许重复pin时对规则明细按pin聚合——同一pin多条合并为一条规则项，各流水明细与豆数写入context字段（固定JSON格式repeatPinDetailList，下游解析须保持一致），避免数据库唯一键冲突与下游逐条发放漏发；单笔/总计超阈值时提交被拒；PRD中重复pin需求需…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向活动提交重复pin聚合为一条规则项，明细写context固定J…

## 定义
定向活动提交（前后端分离新接口）在允许重复pin时对规则明细按pin聚合——同一pin多条合并为一条规则项，各流水明细与豆数写入context字段（固定JSON格式repeatPinDetailList，下游解析须保持一致），避免数据库唯一键冲突与下游逐条发放漏发；单笔/总计超阈值时提交被拒；PRD中重复pin需求需…

## 结构
- [newadmin.jpos-R021] `TargetActivityActionApi.submitActivity`：定向活动提交（前后端分离新接口）在允许重复pin时对规则明细按pin聚合——同一pin多条合并为一条规则项，各流水明细与豆数写入context字段（固定JSON格式repeatPinDetailList，下游解析须保持一致），避免数据库唯一键冲突与下游逐条发放漏发；单笔/总计超阈值时提交被拒；PRD中重复pin需求需引用该context契约口径(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |

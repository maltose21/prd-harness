---
schema_version: 1
id: FINANCE-RULE-219
type: business-rule
title: 定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 tot…
domain: finance
tags:
- 定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次
- 批次归属异常统一按不存在；同 PIN 多行不去重
- applyNo/remark1/remark2 按行原样返回；导出用 500 行游标分页。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用
  500 行游标分页。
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
  legacy_id: newadmin.jpos-R033
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 50
  legacy_end_line: 50
  last_verified_basis: legacy_last_verified
  code_anchor: TargetIssueDetailQueryServiceImpl
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用
    500 行游标分页。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 tot…

## 定义
定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用 500 行游标分页。

## 结构
- [newadmin.jpos-R033] `TargetIssueDetailQueryServiceImpl`：定向发豆明细按活动/批次/PIN/发放状态查询并返回同条件 totalCount；PIN 查询必须先选批次，批次归属异常统一按不存在；同 PIN 多行不去重，applyNo/remark1/remark2 按行原样返回；导出用 500 行游标分页。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:60#TargetIssueDetailQueryServiceImpl,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |

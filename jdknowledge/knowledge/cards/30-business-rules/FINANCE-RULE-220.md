---
schema_version: 1
id: FINANCE-RULE-220
type: business-rule
title: 批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，…
domain: finance
tags:
- 批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数
- 重复 PIN 按行；执行中成功/失败暂为 0
- 待收口任务一次性回写
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。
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
  legacy_id: newadmin.jpos-R034
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 51
  legacy_end_line: 51
  last_verified_basis: legacy_last_verified
  code_anchor: TargetIssueStatServiceImpl.stat
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，…

## 定义
批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。

## 结构
- [newadmin.jpos-R034] `TargetIssueStatServiceImpl.stat`：批次/活动统计直接汇总批次表申请行数、总豆数与成功/失败冗余计数，重复 PIN 按行；执行中成功/失败暂为 0，待收口任务一次性回写，统计仅供展示，不能作为重试/补发写判据。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueStatServiceImpl.java:41#TargetIssueStatServiceImpl.stat,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |

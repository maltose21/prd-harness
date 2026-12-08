---
schema_version: 1
id: FINANCE-RULE-152
type: business-rule
title: 过期推送任务支持按开始日期、plusDays和库区间执行，2026…
domain: finance
tags:
- 过期推送任务支持按开始日期、plusDays和库区间执行
- 2026策略改造要求读取高活/低活策略最大天数
- 无配置时兜底7天
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R019
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireNoticeTaskServiceImpl.expireNoticeWithDay
  source: TRD-批次5
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次5-marketingbeans
  conclusion: 过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期推送任务支持按开始日期、plusDays和库区间执行，2026…

## 定义
过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天

## 结构
- [marketingbeans-R019] `ExpireNoticeTaskServiceImpl.expireNoticeWithDay`:过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天(来源:TRD-2026-H1-16-过期推送上线/功能点,代码已验证ExpireNoticeTaskServiceImpl.expireNoticeWithDay,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans` |

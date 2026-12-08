---
schema_version: 1
id: SEP-RULE-038
type: business-rule
title: 首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能…
domain: sep
tags:
- 首航/业务线过期提醒需先计算待提醒用户和过期积分
- 批量任务异常不能阻断其他业务类型继续处理
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R022
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  code_anchor: ComputeScoreExpiredUserWorker.doWorker
  source: TRD-批次5
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次5-jd-sep
  conclusion: 首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能…

## 定义
首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理

## 结构
- [jd-sep-R022] `ComputeScoreExpiredUserWorker.doWorker`:首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理(来源:TRD-其他-首航过期提醒,代码已验证ComputeScoreExpiredUserWorker.doWorker,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep` |

---
schema_version: 1
id: JOBS-RULE-086
type: business-rule
title: newsoa.jpos · business-rules · 代码…（2）
domain: jobs
tags:
- business-rules
- 代码同步2026-12-08-newsoa.jpos
- jobs
- newsoa.jpos:business-rules#代码同步2026-12-08-newsoa.jpos
summary: '[代码同步2026-12-08-newsoa.jpos] - [newsoa.jpos-R023] JpeasTartgetAccountTaskService.awardJpeas ：新批次发豆执行成功或 REPEAT 后回写明细成功；明确业务失败写
  FAIL+failReason 并结束任务，系统异常不落终态保留…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-12-08-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:business-rules#代码同步2026-12-08-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 34
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  rule_type: section
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: '[代码同步2026-12-08-newsoa.jpos] - [newsoa.jpos-R023] JpeasTartgetAccountTaskService.awardJpeas ：新批次发豆执行成功或 REPEAT
    后回写明细成功；明确业务失败写 FAIL+failReason 并结束任务，系统异常不落终态保留…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · business-rules · 代码…（2）

## 定义
[代码同步2026-12-08-newsoa.jpos] - [newsoa.jpos-R023] JpeasTartgetAccountTaskService.awardJpeas ：新批次发豆执行成功或 REPEAT 后回写明细成功；明确业务失败写 FAIL+failReason 并结束任务，系统异常不落终态保留…

## 结构
#### [代码同步2026-12-08-newsoa.jpos]

- [newsoa.jpos-R023] `JpeasTartgetAccountTaskService.awardJpeas`：新批次发豆执行成功或 REPEAT 后回写明细成功；明确业务失败写 FAIL+failReason 并结束任务，系统异常不落终态保留下轮重试；回写失败也保留任务，依赖 SN 防重复发豆。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:212#JpeasTartgetAccountTaskService.awardJpeas,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-12-08-newsoa.jpos` |

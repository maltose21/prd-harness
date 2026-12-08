---
schema_version: 1
id: JOBS-RULE-083
type: business-rule
title: 定向强制扣豆先查余额，不足按实际余额扣除
domain: jobs
tags:
- 定向强制扣豆先查余额
- 不足按实际余额扣除
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 定向活动强制扣豆前先查询用户京豆账户余额，期望扣豆数超过余额时按实际余额扣除而非失败；扣豆任务涉及余额口径时需按"扣到零为止"而非"全额或失败"表述
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R013
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: JpeasTartgetAccountTaskService.deductJpeas
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newsoa.jpos
  conclusion: 定向活动强制扣豆前先查询用户京豆账户余额，期望扣豆数超过余额时按实际余额扣除而非失败；扣豆任务涉及余额口径时需按"扣到零为止"而非"全额或失败"表述
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向强制扣豆先查余额，不足按实际余额扣除

## 定义
定向活动强制扣豆前先查询用户京豆账户余额，期望扣豆数超过余额时按实际余额扣除而非失败；扣豆任务涉及余额口径时需按"扣到零为止"而非"全额或失败"表述

## 结构
- [newsoa.jpos-R013] `JpeasTartgetAccountTaskService.deductJpeas`：定向活动强制扣豆前先查询用户京豆账户余额，期望扣豆数超过余额时按实际余额扣除而非失败；扣豆任务涉及余额口径时需按"扣到零为止"而非"全额或失败"表述(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos` |

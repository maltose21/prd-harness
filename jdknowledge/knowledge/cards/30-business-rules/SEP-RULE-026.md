---
schema_version: 1
id: SEP-RULE-026
type: business-rule
title: sepsoa取消兑换入参新增rollbackType，异步任务通过…
domain: sep
tags:
- sepsoa取消兑换入参新增rollbackType
- 异步任务通过taskData向mall透传该字段
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: sepsoa取消兑换入参新增 rollbackType ，异步任务通过 taskData 向mall透传该字段
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R011
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: CancelExchangeHandler
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: sepsoa取消兑换入参新增 rollbackType ，异步任务通过 taskData 向mall透传该字段
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# sepsoa取消兑换入参新增rollbackType，异步任务通过…

## 定义
sepsoa取消兑换入参新增 rollbackType ，异步任务通过 taskData 向mall透传该字段

## 结构
- [jd-sep-R011] `CancelExchangeHandler`:sepsoa取消兑换入参新增`rollbackType`，异步任务通过`taskData`向mall透传该字段(来源:TRD-2026-H1-5-取消兑换回滚标识,代码已验证CancelExchangeHandler,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |

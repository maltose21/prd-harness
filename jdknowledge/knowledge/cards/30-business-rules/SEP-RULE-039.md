---
schema_version: 1
id: SEP-RULE-039
type: business-rule
title: 过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明…
domain: sep
tags:
- 过期提醒短信按业务配置分页发送
- 并记录成功/失败统计
- PRD需写明失败重试和阈值口径
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明失败重试和阈值口径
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
  legacy_id: jd-sep-R023
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: SendScoreExpiredNoticeSmsWorker.doBusiness
  source: TRD-批次5
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次5-jd-sep
  conclusion: 过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明失败重试和阈值口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明…

## 定义
过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明失败重试和阈值口径

## 结构
- [jd-sep-R023] `SendScoreExpiredNoticeSmsWorker.doBusiness`:过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明失败重试和阈值口径(来源:TRD-其他-首航过期提醒,代码已验证SendScoreExpiredNoticeSmsWorker.doBusiness,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep` |

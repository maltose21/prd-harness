---
schema_version: 1
id: SEP-RULE-034
type: business-rule
title: jd-sep · business-rules · TRD-批次5…
domain: sep
tags:
- business-rules
- TRD-批次5-jd-sep
- sep
- jd-sep:business-rules#TRD-批次5-jd-sep
summary: '[TRD-批次5-jd-sep] - [jd-sep-R019] ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance :积分兑京豆/挽单前需要按业务身份计算并校验用户可用积分，验资不足不能进入后续兑换链路(来源:TRD-20…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:business-rules#TRD-批次5-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jd-sep
  rule_type: section
  trigger: TRD-批次5-jd-sep
  conclusion: '[TRD-批次5-jd-sep] - [jd-sep-R019] ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance :积分兑京豆/挽单前需要按业务身份计算并校验用户可用积分，验资不足不能进入后续兑换链路(来源:TRD-20…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · business-rules · TRD-批次5…

## 定义
[TRD-批次5-jd-sep] - [jd-sep-R019] ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance :积分兑京豆/挽单前需要按业务身份计算并校验用户可用积分，验资不足不能进入后续兑换链路(来源:TRD-20…

## 结构
#### [TRD-批次5-jd-sep]

- [jd-sep-R019] `ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance`:积分兑京豆/挽单前需要按业务身份计算并校验用户可用积分，验资不足不能进入后续兑换链路(来源:TRD-2025-Q1-10-京豆-挽单验资上线方案,代码已验证ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance,last_verified:2026-09-06)。
- [jd-sep-R020] `ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore`:资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore,last_verified:2026-09-06)。
- [jd-sep-R021] `UserBehaviorServiceImpl.consumeMessage`:用户中心下线后的`se_customer`写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突(来源:TRD-2026-H2-14-se_customer,代码已验证UserBehaviorServiceImpl.consumeMessage,last_verified:2026-09-06)。
- [jd-sep-R022] `ComputeScoreExpiredUserWorker.doWorker`:首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理(来源:TRD-其他-首航过期提醒,代码已验证ComputeScoreExpiredUserWorker.doWorker,last_verified:2026-09-06)。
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

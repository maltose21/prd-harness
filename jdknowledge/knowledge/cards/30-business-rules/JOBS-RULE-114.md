---
schema_version: 1
id: JOBS-RULE-114
type: business-rule
title: 过期扣减受isRealDeduct开关控制，演练时只打印“模拟扣豆…
domain: jobs
tags:
- 过期扣减受isRealDeduct开关控制
- 演练时只打印“模拟扣豆not real deduct”
- 正式打开后才调用账本扣减
- 余额
- 台账
- 明细
- 流水
- 查询
summary: 过期扣减受 isRealDeduct 开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减
confidence: tentative
source_refs:
- applications/points-expire/system_facts/business-rules.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire-R008
  legacy_type: rule
  legacy_path: applications/points-expire/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: UserExpireBeansDeductHandler.deductExpireBeans
  source: TRD-批次5
  repo: points-expire
  rule_type: rule
  trigger: TRD-批次5-points-expire
  conclusion: 过期扣减受 isRealDeduct 开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期扣减受isRealDeduct开关控制，演练时只打印“模拟扣豆…

## 定义
过期扣减受 isRealDeduct 开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减

## 结构
- [points-expire-R008] `UserExpireBeansDeductHandler.deductExpireBeans`:过期扣减受`isRealDeduct`开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.deductExpireBeans,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/business-rules.md#TRD-批次5-points-expire` |

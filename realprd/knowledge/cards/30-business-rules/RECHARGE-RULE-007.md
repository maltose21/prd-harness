---
schema_version: 1
id: RECHARGE-RULE-007
type: business-rule
title: recharge · 7. 操作可用性双重门控（checkOptA…
domain: recharge
tags:
- '7.'
- 操作可用性双重门控
- checkOptAvailable
- recharge
- recharge:7. 操作可用性双重门控（checkOptAvailable）
summary: 7. 操作可用性双重门控（checkOptAvailable） 每个 pipeline 步骤执行前必须同时满足两个条件，否则提前返回（跳过该步）。 [core:代码分析 RechargePipLineUtils.java checkOptAvailable
  40-49] 1. 当前活动类型的 supportedOpe…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#7. 操作可用性双重门控（checkOptAvailable）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:7. 操作可用性双重门控（checkOptAvailable）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 157
  legacy_end_line: 164
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7. 操作可用性双重门控（checkOptAvailable）
  conclusion: 7. 操作可用性双重门控（checkOptAvailable） 每个 pipeline 步骤执行前必须同时满足两个条件，否则提前返回（跳过该步）。 [core:代码分析 RechargePipLineUtils.java
    checkOptAvailable 40-49] 1. 当前活动类型的 supportedOpe…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 7. 操作可用性双重门控（checkOptA…

## 定义
7. 操作可用性双重门控（checkOptAvailable） 每个 pipeline 步骤执行前必须同时满足两个条件，否则提前返回（跳过该步）。 [core:代码分析 RechargePipLineUtils.java checkOptAvailable 40-49] 1. 当前活动类型的 supportedOpe…

## 结构
#### 7. 操作可用性双重门控（checkOptAvailable）

每个 pipeline 步骤执行前必须同时满足两个条件，否则提前返回（跳过该步）。`[core:代码分析 RechargePipLineUtils.java checkOptAvailable 40-49]`
1. 当前活动类型的 `supportedOperateTypes` 包含该操作（活动维度允许）
2. 当前订单状态的 `nextOptSet` 包含该操作（状态机维度允许）

这是充值流程"哪些步骤执行、哪些跳过"的唯一判定机制：既由活动类型静态配置裁剪流程，也由状态机动态控制可推进的下一步，同时防止重复执行已完成步骤（操作级幂等）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#7. 操作可用性双重门控（checkOptAvailable）` |

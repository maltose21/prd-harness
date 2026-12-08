---
schema_version: 1
id: RECOMMENDATION-RULE-005
type: business-rule
title: recommendation · 商详卡权益楼层（代码细节）
domain: recommendation
tags:
- 商详卡权益楼层
- 代码细节
- recommendation
- recommendation:商详卡权益楼层（代码细节）
summary: 商详卡权益楼层（代码细节） - 策略类 ： CardRightRechargeInfoStrategy - 与即买即用的差异 ：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定
  - 每类卡返回一张的PK ：同活动类型下多张卡时，按力度比取 max 胜出；力度比相同则…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#商详卡权益楼层（代码细节）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:商详卡权益楼层（代码细节）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 71
  legacy_end_line: 78
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 商详卡权益楼层（代码细节）
  conclusion: 商详卡权益楼层（代码细节） - 策略类 ： CardRightRechargeInfoStrategy - 与即买即用的差异 ：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定
    - 每类卡返回一张的PK ：同活动类型下多张卡时，按力度比取 max 胜出；力度比相同则…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 商详卡权益楼层（代码细节）

## 定义
商详卡权益楼层（代码细节） - 策略类 ： CardRightRechargeInfoStrategy - 与即买即用的差异 ：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定 - 每类卡返回一张的PK ：同活动类型下多张卡时，按力度比取 max 胜出；力度比相同则…

## 结构
#### 商详卡权益楼层（代码细节）

- **策略类**：`CardRightRechargeInfoStrategy`
- **与即买即用的差异**：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定
- **每类卡返回一张的PK**：同活动类型下多张卡时，按力度比取 max 胜出；力度比相同则取 actId 更大的一张。力度比 =（赠金 + 本次活动赠金）÷（本金 + 本次充值本金）

[core:代码分析 CardRightRechargeInfoStrategy.java#doDecideCardWithRechargeInfo]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#商详卡权益楼层（代码细节）` |

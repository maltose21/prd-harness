---
schema_version: 1
id: RECOMMENDATION-RULE-022
type: business-rule
title: recommendation · 商详卡权益楼层（独立链路）
domain: recommendation
tags:
- 商详卡权益楼层
- 独立链路
- recommendation
- recommendation:商详卡权益楼层（独立链路）
summary: 商详卡权益楼层（独立链路） 注意 ：商详卡权益和即买即用是 两条独立链路 ，不能混为一谈。即买即用=结算流程，商详卡权益=商详流程。 - 调用方 ：到手价中台（商详链路的统一入口） - 与即买即用的差异 ：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定
  [来源:P…
confidence: tentative
source_refs:
- knowledge/product-facts/recommendation.md#商详卡权益楼层（独立链路）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:商详卡权益楼层（独立链路）
  legacy_type: section
  legacy_path: product-facts/recommendation.md
  legacy_line: 67
  legacy_end_line: 75
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 商详卡权益楼层（独立链路）
  conclusion: 商详卡权益楼层（独立链路） 注意 ：商详卡权益和即买即用是 两条独立链路 ，不能混为一谈。即买即用=结算流程，商详卡权益=商详流程。 - 调用方 ：到手价中台（商详链路的统一入口） - 与即买即用的差异 ：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定
    [来源:P…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 商详卡权益楼层（独立链路）

## 定义
商详卡权益楼层（独立链路） 注意 ：商详卡权益和即买即用是 两条独立链路 ，不能混为一谈。即买即用=结算流程，商详卡权益=商详流程。 - 调用方 ：到手价中台（商详链路的统一入口） - 与即买即用的差异 ：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定 [来源:P…

## 结构
#### 商详卡权益楼层（独立链路）

> **注意**：商详卡权益和即买即用是**两条独立链路**，不能混为一谈。即买即用=结算流程，商详卡权益=商详流程。

- **调用方**：到手价中台（商详链路的统一入口）
- **与即买即用的差异**：商详场景跳过部分前置条件（特殊费项、支付方式、支付工具、虚拟资产余额判断），因为商详时这些信息不确定

[来源:PRD确认 2026-06-04]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recommendation.md#商详卡权益楼层（独立链路）` |

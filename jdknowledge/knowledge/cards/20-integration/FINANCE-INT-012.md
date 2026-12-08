---
schema_version: 1
id: FINANCE-INT-012
type: integration
title: bean-deduction-rule · responsibil…（4）
domain: finance
tags:
- responsibilities
- TRD-批次3-bean-deduction-rule
- finance
- bean-deduction-rule:responsibilities#TRD-批次3-bean-deduction-rule
summary: '[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口明确本仓负责抵扣SDK计算入参/出参规则，不负责礼品订单主流程编排。 - TRD-2025-Q2-5-店铺维度抵扣屏蔽明确本仓负责抵扣平台配置管理、规则表达式生成和SDK屏蔽执行。
  - TRD-2025-Q3-1…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/responsibilities.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:responsibilities#TRD-批次3-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: bean-deduction-rule
  upstream: bean-deduction-rule
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · responsibil…（4）

## 定义
[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口明确本仓负责抵扣SDK计算入参/出参规则，不负责礼品订单主流程编排。 - TRD-2025-Q2-5-店铺维度抵扣屏蔽明确本仓负责抵扣平台配置管理、规则表达式生成和SDK屏蔽执行。 - TRD-2025-Q3-1…

## 结构
#### [TRD-批次3-bean-deduction-rule]

- TRD-2025-Q1-07-送礼京豆接口明确本仓负责抵扣SDK计算入参/出参规则，不负责礼品订单主流程编排。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽明确本仓负责抵扣平台配置管理、规则表达式生成和SDK屏蔽执行。
- TRD-2025-Q3-15-小额灵活抵扣明确本仓负责站点和规则阈值配置能力，业务目标是支持低门槛小额抵扣。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽明确本仓负责把`shopId`从商品属性透传到计算链路，并返回店铺不可用原因。
- TRD-2025-Q4-抵扣问题修复的4合1调用链路只把jingbean-core视为调用/承接方；规则表达式、屏蔽维度和阈值仍归本仓维护。
- TRD-2025-Q1-07-送礼京豆自测明确本仓需要支持多SKU场景的可用豆解释，不能只返回订单级单值。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/responsibilities.md#TRD-批次3-bean-deduction-rule` |

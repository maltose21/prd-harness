---
schema_version: 1
id: FINANCE-INT-008
type: integration
title: bean-deduction-rule · events · TR…
domain: finance
tags:
- events
- TRD-批次3-bean-deduction-rule
- finance
- bean-deduction-rule:events#TRD-批次3-bean-deduction-rule
summary: '[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口：抵扣计算接口是同步SDK/JSF调用，不新增MQ事件，观测重点是调用成功率和错误码。 - TRD-2025-Q2-5-店铺维度抵扣屏蔽：屏蔽配置管理不新增Worker，规则变更后的生效事件体现在规则表达式更新和…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/events.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:events#TRD-批次3-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/events.md
  legacy_line: 12
  legacy_end_line: 19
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

# bean-deduction-rule · events · TR…

## 定义
[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口：抵扣计算接口是同步SDK/JSF调用，不新增MQ事件，观测重点是调用成功率和错误码。 - TRD-2025-Q2-5-店铺维度抵扣屏蔽：屏蔽配置管理不新增Worker，规则变更后的生效事件体现在规则表达式更新和…

## 结构
#### [TRD-批次3-bean-deduction-rule]

- TRD-2025-Q1-07-送礼京豆接口：抵扣计算接口是同步SDK/JSF调用，不新增MQ事件，观测重点是调用成功率和错误码。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽：屏蔽配置管理不新增Worker，规则变更后的生效事件体现在规则表达式更新和SDK读取结果。
- TRD-2025-Q3-15-小额灵活抵扣：站点金额阈值配置变更后应通过后台配置保存和规则计算监控确认，无单独消息补偿链路。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽：店铺屏蔽上线要同时验证管理端新增/查询/删除与SDK试算/正式计算，避免只看发布事件。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽：上线监控关注`sdk.master.beanDeductionRuleService.deductionRuleCalc`和“规则计算出错!”日志。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽：店铺维度命中失败属于规则计算结果事件，需在调用方展示不可用原因而不是触发异步补偿。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/events.md#TRD-批次3-bean-deduction-rule` |

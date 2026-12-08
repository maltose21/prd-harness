---
schema_version: 1
id: FINANCE-INT-005
type: integration
title: bean-deduction-rule · capabilitie…（5）
domain: finance
tags:
- capabilities
- TRD-批次3-bean-deduction-rule
- finance
- bean-deduction-rule:capabilities#TRD-批次3-bean-deduction-rule
summary: '[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口补充抵扣计算模式能力：送礼场景需要在扩展参数中表达“整单可用豆取所有SKU最小值”。 - TRD-2025-Q2-5-店铺维度抵扣屏蔽补充屏蔽配置能力：管理端维护商家ID屏蔽并生成规则表达式，接口仍按查询类幂等处…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/capabilities.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:capabilities#TRD-批次3-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/capabilities.md
  legacy_line: 33
  legacy_end_line: 40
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

# bean-deduction-rule · capabilitie…（5）

## 定义
[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口补充抵扣计算模式能力：送礼场景需要在扩展参数中表达“整单可用豆取所有SKU最小值”。 - TRD-2025-Q2-5-店铺维度抵扣屏蔽补充屏蔽配置能力：管理端维护商家ID屏蔽并生成规则表达式，接口仍按查询类幂等处…

## 结构
#### [TRD-批次3-bean-deduction-rule]

- TRD-2025-Q1-07-送礼京豆接口补充抵扣计算模式能力：送礼场景需要在扩展参数中表达“整单可用豆取所有SKU最小值”。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽补充屏蔽配置能力：管理端维护商家ID屏蔽并生成规则表达式，接口仍按查询类幂等处理。
- TRD-2025-Q3-15-小额灵活抵扣补充小额规则配置能力：站点/规则配置中的实物启用金额需支持两位小数，用于低门槛小额抵扣。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽补充店铺维度屏蔽能力：平台页面同一套维护商家/店铺，SDK计算前注入`shopId`。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽补充试算一致性能力：`deductionRuleCalc`和`deductionRulePreCalc`都要把屏蔽维度扩展为类目+商家+店铺。
- TRD-2025-Q1-07-送礼京豆自测补充结果解释能力：需要将商品不可抵扣原因、可用豆为0和订单启用金额不足区分展示。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/capabilities.md#TRD-批次3-bean-deduction-rule` |

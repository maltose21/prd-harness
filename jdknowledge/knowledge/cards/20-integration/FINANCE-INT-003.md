---
schema_version: 1
id: FINANCE-INT-003
type: integration
title: bean-deduction-rule · capabilitie…（3）
domain: finance
tags:
- capabilities
- C2. 抵扣规则后台维护
- finance
- bean-deduction-rule:capabilities#C2. 抵扣规则后台维护
summary: C2. 抵扣规则后台维护 - 业务说明：保存和修改抵扣规则、用户规则、站点渠道配置。 - upstream： - 运营后台用户 - downstream： - 规则库/操作日志
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/capabilities.md#C2. 抵扣规则后台维护
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:capabilities#C2. 抵扣规则后台维护
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  upstream: bean-deduction-rule
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · capabilitie…（3）

## 定义
C2. 抵扣规则后台维护 - 业务说明：保存和修改抵扣规则、用户规则、站点渠道配置。 - upstream： - 运营后台用户 - downstream： - 规则库/操作日志

## 结构
##### C2. 抵扣规则后台维护

- 业务说明：保存和修改抵扣规则、用户规则、站点渠道配置。
- upstream：
- 运营后台用户
- downstream：
- 规则库/操作日志

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/capabilities.md#C2. 抵扣规则后台维护` |

---
schema_version: 1
id: FINANCE-INT-011
type: integration
title: bean-deduction-rule · responsibil…（3）
domain: finance
tags:
- responsibilities
- 职责边界判断
- finance
- bean-deduction-rule:responsibilities#职责边界判断
summary: 职责边界判断 - 若需求需要“京豆抵扣规则配置与试算”，优先纳入 bean-deduction-rule 影响范围。 - 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 bean-deduction-rule
  。 - 跨仓事实以本目录 capabilities.md 的 upst…
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/responsibilities.md#职责边界判断
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:responsibilities#职责边界判断
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/responsibilities.md
  legacy_line: 17
  legacy_end_line: 21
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

# bean-deduction-rule · responsibil…（3）

## 定义
职责边界判断 - 若需求需要“京豆抵扣规则配置与试算”，优先纳入 bean-deduction-rule 影响范围。 - 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 bean-deduction-rule 。 - 跨仓事实以本目录 capabilities.md 的 upst…

## 结构
#### 职责边界判断

- 若需求需要“京豆抵扣规则配置与试算”，优先纳入 `bean-deduction-rule` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `bean-deduction-rule`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/responsibilities.md#职责边界判断` |

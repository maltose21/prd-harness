---
schema_version: 1
id: SEP-RULE-066
type: business-rule
title: jd-sep · common-risks · TRD-批次5-j…
domain: sep
tags:
- common-risks
- TRD-批次5-jd-sep
- sep
- jd-sep:common-risks#TRD-批次5-jd-sep
summary: '[TRD-批次5-jd-sep] - TRD-2026-H2-14指出“查缓存→查DB→插入”的check-then-act不是原子操作，首轮并发会穿透缓存并触发 se customer 唯一键冲突。 - TRD-2025-Q1-10洗豆异常场景必须区分“积分已扣、京豆未发”“积分未扣、京豆未发”“回滚失败”三类，不…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/common-risks.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:common-risks#TRD-批次5-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/common-risks.md
  legacy_line: 26
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jd-sep
  rule_type: section
  trigger: TRD-批次5-jd-sep
  conclusion: '[TRD-批次5-jd-sep] - TRD-2026-H2-14指出“查缓存→查DB→插入”的check-then-act不是原子操作，首轮并发会穿透缓存并触发 se customer 唯一键冲突。 - TRD-2025-Q1-10洗豆异常场景必须区分“积分已扣、京豆未发”“积分未扣、京豆未发”“回滚失败”三类，不…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · common-risks · TRD-批次5-j…

## 定义
[TRD-批次5-jd-sep] - TRD-2026-H2-14指出“查缓存→查DB→插入”的check-then-act不是原子操作，首轮并发会穿透缓存并触发 se customer 唯一键冲突。 - TRD-2025-Q1-10洗豆异常场景必须区分“积分已扣、京豆未发”“积分未扣、京豆未发”“回滚失败”三类，不…

## 结构
#### [TRD-批次5-jd-sep]

- TRD-2026-H2-14指出“查缓存→查DB→插入”的check-then-act不是原子操作，首轮并发会穿透缓存并触发`se_customer`唯一键冲突。
- TRD-2025-Q1-10洗豆异常场景必须区分“积分已扣、京豆未发”“积分未扣、京豆未发”“回滚失败”三类，不可只给统一失败提示。
- TRD-2025-Q1-10挽单验资若绕过余额校验，可能导致用户积分不足仍进入兑换或补偿，带来资损和对账差异。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/common-risks.md#TRD-批次5-jd-sep` |

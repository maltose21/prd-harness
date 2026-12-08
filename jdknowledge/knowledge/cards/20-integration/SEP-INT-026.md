---
schema_version: 1
id: SEP-INT-026
type: integration
title: jd-sep · responsibilities · TRD-批…（2）
domain: sep
tags:
- responsibilities
- TRD-批次5-jd-sep
- sep
- jd-sep:responsibilities#TRD-批次5-jd-sep
summary: '[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆时jd-sep负责“资产侧”语义：校验活动与商品、验证用户积分余额、发起积分消费，并把兑换结果交给下游结转。 - TRD-2025-Q1-10应急预案要求兑换失败时能按pin定位失败清单，并区分回滚积分操作与回滚京豆操作的责任边界。
  - TRD-2…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/responsibilities.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:responsibilities#TRD-批次5-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/responsibilities.md
  legacy_line: 31
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · responsibilities · TRD-批…（2）

## 定义
[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆时jd-sep负责“资产侧”语义：校验活动与商品、验证用户积分余额、发起积分消费，并把兑换结果交给下游结转。 - TRD-2025-Q1-10应急预案要求兑换失败时能按pin定位失败清单，并区分回滚积分操作与回滚京豆操作的责任边界。 - TRD-2…

## 结构
#### [TRD-批次5-jd-sep]

- TRD-2025-Q1-10洗豆时jd-sep负责“资产侧”语义：校验活动与商品、验证用户积分余额、发起积分消费，并把兑换结果交给下游结转。
- TRD-2025-Q1-10应急预案要求兑换失败时能按pin定位失败清单，并区分回滚积分操作与回滚京豆操作的责任边界。
- TRD-2026-H2-14 se_customer并发复盘要求jd-sep在MQ消费、SOA同步和Task兜底三类入口上承担重复写入的收敛责任。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/responsibilities.md#TRD-批次5-jd-sep` |

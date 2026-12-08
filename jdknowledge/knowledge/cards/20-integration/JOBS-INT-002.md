---
schema_version: 1
id: JOBS-INT-002
type: integration
title: jbeanAccount · capabilities · C1.…
domain: jobs
tags:
- capabilities
- C1. 年度过期京豆工具链
- jobs
- jbeanAccount:capabilities#C1. 年度过期京豆工具链
summary: C1. 年度过期京豆工具链 - 业务说明：按年度/月度余额快照计算、扣除和回滚过期京豆。 - upstream： - 人工/运维工具入口 - downstream： - jifen-soa 账户/流水 - 年度/月度余额表
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/capabilities.md#C1. 年度过期京豆工具链
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jbeanAccount:capabilities#C1. 年度过期京豆工具链
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jbeanAccount
  upstream: jbeanAccount
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · capabilities · C1.…

## 定义
C1. 年度过期京豆工具链 - 业务说明：按年度/月度余额快照计算、扣除和回滚过期京豆。 - upstream： - 人工/运维工具入口 - downstream： - jifen-soa 账户/流水 - 年度/月度余额表

## 结构
##### C1. 年度过期京豆工具链

- 业务说明：按年度/月度余额快照计算、扣除和回滚过期京豆。
- upstream：
- 人工/运维工具入口
- downstream：
- jifen-soa 账户/流水
- 年度/月度余额表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/capabilities.md#C1. 年度过期京豆工具链` |

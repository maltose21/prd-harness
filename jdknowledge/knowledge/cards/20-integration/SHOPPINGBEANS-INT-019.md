---
schema_version: 1
id: SHOPPINGBEANS-INT-019
type: integration
title: admin.shoppingbeans.jd.local · re…（3）
domain: shoppingbeans
tags:
- responsibilities
- 职责边界判断
- shoppingbeans
- admin.shoppingbeans.jd.local:responsibilities#职责边界判断
summary: 职责边界判断 - 若需求需要“购物返豆/商业化积分后台与任务”，优先纳入 admin.shoppingbeans.jd.local 影响范围。 - 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到
  admin.shoppingbeans.jd.local 。 - 跨仓事实以本目录…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md#职责边界判断
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:responsibilities#职责边界判断
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md
  legacy_line: 17
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · re…（3）

## 定义
职责边界判断 - 若需求需要“购物返豆/商业化积分后台与任务”，优先纳入 admin.shoppingbeans.jd.local 影响范围。 - 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 admin.shoppingbeans.jd.local 。 - 跨仓事实以本目录…

## 结构
#### 职责边界判断

- 若需求需要“购物返豆/商业化积分后台与任务”，优先纳入 `admin.shoppingbeans.jd.local` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `admin.shoppingbeans.jd.local`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md#职责边界判断` |

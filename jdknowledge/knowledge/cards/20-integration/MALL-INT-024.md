---
schema_version: 1
id: MALL-INT-024
type: integration
title: point-shop-sep-score · responsibi…（3）
domain: mall
tags:
- responsibilities
- 职责边界判断
- mall
- point-shop-sep-score:responsibilities#职责边界判断
summary: 职责边界判断 - 若需求需要“积分发放/消费/回滚与风控 SaaS”，优先纳入 point-shop-sep-score 影响范围。 - 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 point-shop-sep-score
  。 - 跨仓事实以本目录 capabilities.…
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/responsibilities.md#职责边界判断
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:responsibilities#职责边界判断
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/responsibilities.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep-score
  upstream: point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep-score · responsibi…（3）

## 定义
职责边界判断 - 若需求需要“积分发放/消费/回滚与风控 SaaS”，优先纳入 point-shop-sep-score 影响范围。 - 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 point-shop-sep-score 。 - 跨仓事实以本目录 capabilities.…

## 结构
#### 职责边界判断

- 若需求需要“积分发放/消费/回滚与风控 SaaS”，优先纳入 `point-shop-sep-score` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `point-shop-sep-score`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/responsibilities.md#职责边界判断` |

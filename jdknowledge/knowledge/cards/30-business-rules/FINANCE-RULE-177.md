---
schema_version: 1
id: FINANCE-RULE-177
type: business-rule
title: marketingbeans · common-risks · T…（3）
domain: finance
tags:
- common-risks
- TRD-批次5-marketingbeans
- finance
- marketingbeans:common-risks#TRD-批次5-marketingbeans
summary: '[TRD-批次5-marketingbeans] - TRD-2025-Q1-26回滚接口若只依赖数据库唯一键兜底，并发请求会先进入写路径再报错，需前置分布式锁和幂等查询。 - TRD-2025-Q2-35按pin+statType+date等非唯一索引更新用户统计会产生间隙锁，不同积分类型并发时死锁概率上升。
  -…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/common-risks.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:common-risks#TRD-批次5-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/common-risks.md
  legacy_line: 33
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次5-marketingbeans
  conclusion: '[TRD-批次5-marketingbeans] - TRD-2025-Q1-26回滚接口若只依赖数据库唯一键兜底，并发请求会先进入写路径再报错，需前置分布式锁和幂等查询。 - TRD-2025-Q2-35按pin+statType+date等非唯一索引更新用户统计会产生间隙锁，不同积分类型并发时死锁概率上升。
    -…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · common-risks · T…（3）

## 定义
[TRD-批次5-marketingbeans] - TRD-2025-Q1-26回滚接口若只依赖数据库唯一键兜底，并发请求会先进入写路径再报错，需前置分布式锁和幂等查询。 - TRD-2025-Q2-35按pin+statType+date等非唯一索引更新用户统计会产生间隙锁，不同积分类型并发时死锁概率上升。 -…

## 结构
#### [TRD-批次5-marketingbeans]

- TRD-2025-Q1-26回滚接口若只依赖数据库唯一键兜底，并发请求会先进入写路径再报错，需前置分布式锁和幂等查询。
- TRD-2025-Q2-35按pin+statType+date等非唯一索引更新用户统计会产生间隙锁，不同积分类型并发时死锁概率上升。
- TRD-2026-H1-16营销豆work若数据库与缓存双写极端不一致，过期推送策略仍需用默认天数兜底并保留旧任务兼容。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/common-risks.md#TRD-批次5-marketingbeans` |

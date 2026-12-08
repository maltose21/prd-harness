---
schema_version: 1
id: CLAIMFUND-RULE-020
type: business-rule
title: claim-fund · 历史坑与已排除方案
domain: claim-fund
tags:
- 历史坑与已排除方案
- claim-fund
- claim-fund:历史坑与已排除方案
summary: 历史坑与已排除方案 - ⚠️ 认款审批是异步的（Worker轮询120s），从发起到完成有显著时间差 - ⚠️ 三个Worker分工明确但可能重复处理同一数据，需分布式锁保障 - ⚠️ XBP Agent智能审核和KA人工审核是两条路径，最终都回到同一状态机
confidence: tentative
source_refs:
- knowledge/product-facts/claim-fund.md#历史坑与已排除方案
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:历史坑与已排除方案
  legacy_type: section
  legacy_path: product-facts/claim-fund.md
  legacy_line: 40
  legacy_end_line: 45
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 历史坑与已排除方案
  conclusion: 历史坑与已排除方案 - ⚠️ 认款审批是异步的（Worker轮询120s），从发起到完成有显著时间差 - ⚠️ 三个Worker分工明确但可能重复处理同一数据，需分布式锁保障 - ⚠️ XBP Agent智能审核和KA人工审核是两条路径，最终都回到同一状态机
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 历史坑与已排除方案

## 定义
历史坑与已排除方案 - ⚠️ 认款审批是异步的（Worker轮询120s），从发起到完成有显著时间差 - ⚠️ 三个Worker分工明确但可能重复处理同一数据，需分布式锁保障 - ⚠️ XBP Agent智能审核和KA人工审核是两条路径，最终都回到同一状态机

## 结构
#### 历史坑与已排除方案

- ⚠️ 认款审批是异步的（Worker轮询120s），从发起到完成有显著时间差
- ⚠️ 三个Worker分工明确但可能重复处理同一数据，需分布式锁保障
- ⚠️ XBP Agent智能审核和KA人工审核是两条路径，最终都回到同一状态机

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/claim-fund.md#历史坑与已排除方案` |

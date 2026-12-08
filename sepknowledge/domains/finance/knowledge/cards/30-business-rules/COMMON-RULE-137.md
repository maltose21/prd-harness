---
schema_version: 1
id: COMMON-RULE-137
type: business-rule
title: thinking-patterns-framework · 迁移/…
domain: common
tags:
- thinking-patterns-framework
- 迁移/分工 overlay 输出范式（积
- common
- common:thinking-patterns-framework.md#迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）
summary: 迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 440
  legacy_end_line: 450
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）
  conclusion: 迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 迁移/…

## 定义
迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）

## 结构
##### 迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）

❌ **坏**（"部分逻辑迁到新架构"）：
> 兑换能力改为 fin-point-mall 承接。

✅ **好**（逐条✅/❌→分工表，迁移=转数据非删除）：
> | 规则 | 负责系统 | 变更 |
> |------|---------|------|
> | 风控/资格校验 | jd-sep | ✅ 不变 |
> | 库存扣减/积分扣减 | fin-point-mall | ❌→ 迁至新架构，jd-sep 透传订单上下文 |
> 切量：灰度组/对照组。先改配置再上线。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#迁移/分工 overlay 输出范式（积分商城新老架构迁移高频）` |

---
schema_version: 1
id: BUSINESSRULES-RULE-007
type: business-rule
title: business-rules · 充值域规则
domain: business-rules
tags:
- 充值域规则
- business-rules
- business-rules:充值域规则
summary: 充值域规则 规则 适用范围 来源 --- ------ --------- ------ R1 充值操作严格遵循生命周期状态机，不可跳步 所有充值流程 代码架构 R2 每种卡类型×充值方式=独立活动类型，各自定义支持的操作集合
  充值能力扩展 代码架构 R3 预占成功但下单失败必须回滚预占 充值流程 代码架构 R4 转…
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#充值域规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:充值域规则
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 90
  legacy_end_line: 100
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 充值域规则
  conclusion: 充值域规则 规则 适用范围 来源 --- ------ --------- ------ R1 充值操作严格遵循生命周期状态机，不可跳步 所有充值流程 代码架构 R2 每种卡类型×充值方式=独立活动类型，各自定义支持的操作集合
    充值能力扩展 代码架构 R3 预占成功但下单失败必须回滚预占 充值流程 代码架构 R4 转…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 充值域规则

## 定义
充值域规则 规则 适用范围 来源 --- ------ --------- ------ R1 充值操作严格遵循生命周期状态机，不可跳步 所有充值流程 代码架构 R2 每种卡类型×充值方式=独立活动类型，各自定义支持的操作集合 充值能力扩展 代码架构 R3 预占成功但下单失败必须回滚预占 充值流程 代码架构 R4 转…

## 结构
#### 充值域规则

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| R1 | 充值操作严格遵循生命周期状态机，不可跳步 | 所有充值流程 | 代码架构 |
| R2 | 每种卡类型×充值方式=独立活动类型，各自定义支持的操作集合 | 充值能力扩展 | 代码架构 |
| R3 | 预占成功但下单失败必须回滚预占 | 充值流程 | 代码架构 |
| R4 | 转赠场景：红包核销和礼品卡下单不是原子操作，需补偿机制 | 转赠充值 | 代码架构 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#充值域规则` |

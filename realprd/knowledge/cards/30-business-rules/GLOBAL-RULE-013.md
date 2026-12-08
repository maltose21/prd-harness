---
schema_version: 1
id: GLOBAL-RULE-013
type: business-rule
title: global · 不可违反原则
domain: global
tags:
- 不可违反原则
- global
- global:不可违反原则
summary: 不可违反原则 产品级硬约束，任何需求分析/PRD 输出不得违反 1. 返回完整数据 — 中台不做展示裁剪，各端怎么展示是各端的事 2. 策略模式扩展 — 新增卡类型/能力遵循现有策略模式，不另起架构 3. 入会判断按单卡独立
  — 不做店铺维度聚合，按单张卡判断 4. 多卡选优兜底取活动ID最大 — 比例相同时取最近创…
confidence: tentative
source_refs:
- knowledge/modules/global.md#不可违反原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:不可违反原则
  legacy_type: section
  legacy_path: modules/global.md
  legacy_line: 56
  legacy_end_line: 70
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 不可违反原则
  conclusion: 不可违反原则 产品级硬约束，任何需求分析/PRD 输出不得违反 1. 返回完整数据 — 中台不做展示裁剪，各端怎么展示是各端的事 2. 策略模式扩展 — 新增卡类型/能力遵循现有策略模式，不另起架构 3. 入会判断按单卡独立
    — 不做店铺维度聚合，按单张卡判断 4. 多卡选优兜底取活动ID最大 — 比例相同时取最近创…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 不可违反原则

## 定义
不可违反原则 产品级硬约束，任何需求分析/PRD 输出不得违反 1. 返回完整数据 — 中台不做展示裁剪，各端怎么展示是各端的事 2. 策略模式扩展 — 新增卡类型/能力遵循现有策略模式，不另起架构 3. 入会判断按单卡独立 — 不做店铺维度聚合，按单张卡判断 4. 多卡选优兜底取活动ID最大 — 比例相同时取最近创…

## 结构
#### 不可违反原则

> 产品级硬约束，任何需求分析/PRD 输出不得违反

1. **返回完整数据** — 中台不做展示裁剪，各端怎么展示是各端的事
2. **策略模式扩展** — 新增卡类型/能力遵循现有策略模式，不另起架构
3. **入会判断按单卡独立** — 不做店铺维度聚合，按单张卡判断
4. **多卡选优兜底取活动ID最大** — 比例相同时取最近创建的活动
5. **接口切换一刀切** — 不保留旧逻辑做降级
6. **复用已有RPC通道** — 调用外部系统走已有接口，不另建
7. **余额=本金+赠金** — 对外返回的余额是合计
8. **异常返回错误状态** — 不静默降级为空/0
9. **数据透传不过滤** — 下游返什么就透传什么
10. **幂等保障** — 重复请求不能导致重复扣款/充值

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/modules/global.md#不可违反原则` |

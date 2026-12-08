---
schema_version: 1
id: BUSINESSRULES-RULE-005
type: business-rule
title: business-rules · 卡中台通用规则
domain: business-rules
tags:
- 卡中台通用规则
- business-rules
- business-rules:卡中台通用规则
summary: 卡中台通用规则 基于代码库分析和 PRD-2026-001 产品确认提取。 规则 适用范围 来源 --- ------ --------- ------ G1 余额 = 本金 + 全部赠金（充值赠金 + 营销赠金） 所有余额展示场景
  PM确认 2026-06 G2 异常时返回错误状态，不静默降级为空/0 所有对外接口…
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#卡中台通用规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:卡中台通用规则
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 59
  legacy_end_line: 75
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡中台通用规则
  conclusion: 卡中台通用规则 基于代码库分析和 PRD-2026-001 产品确认提取。 规则 适用范围 来源 --- ------ --------- ------ G1 余额 = 本金 + 全部赠金（充值赠金 + 营销赠金）
    所有余额展示场景 PM确认 2026-06 G2 异常时返回错误状态，不静默降级为空/0 所有对外接口…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 卡中台通用规则

## 定义
卡中台通用规则 基于代码库分析和 PRD-2026-001 产品确认提取。 规则 适用范围 来源 --- ------ --------- ------ G1 余额 = 本金 + 全部赠金（充值赠金 + 营销赠金） 所有余额展示场景 PM确认 2026-06 G2 异常时返回错误状态，不静默降级为空/0 所有对外接口…

## 结构
#### 卡中台通用规则

> 基于代码库分析和 PRD-2026-001 产品确认提取。

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| G1 | 余额 = 本金 + 全部赠金（充值赠金 + 营销赠金） | 所有余额展示场景 | PM确认 2026-06 |
| G2 | 异常时返回错误状态，不静默降级为空/0 | 所有对外接口 | PM确认 2026-06 |
| G3 | 数据透传不过滤：下游返什么就透传什么 | 聚合类查询接口 | PM确认 2026-06 |
| G4 | 接口切换一刀切，不保留旧逻辑做降级 | 接口迭代场景 | PM确认 2026-06 |
| G5 | 新增卡类型/能力遵循策略模式扩展，不另起架构 | 所有新增能力 | 代码架构 |
| G6 | 调用外部系统走已有RPC通道，不另建 | 所有外部调用 | 代码架构 |
| G7 | 中台返回完整数据，不做前端展示裁剪 | 所有对外接口 | PM确认 2026-06 |
| G8 | 重复请求不能导致重复扣款/充值（重复触发保护） | 所有写操作 | 代码架构 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#卡中台通用规则` |

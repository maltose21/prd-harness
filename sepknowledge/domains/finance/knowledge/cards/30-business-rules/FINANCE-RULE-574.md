---
schema_version: 1
id: FINANCE-RULE-574
type: business-rule
title: system-overview · 不可违反原则（代码级硬约束）
domain: finance
tags:
- system-overview
- 不可违反原则（代码级硬约束）
- finance
- finance:system-overview.md#不可违反原则（代码级硬约束）
summary: 不可违反原则（代码级硬约束）
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#不可违反原则（代码级硬约束）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#不可违反原则（代码级硬约束）
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 26
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 不可违反原则（代码级硬约束）
  conclusion: 不可违反原则（代码级硬约束）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 不可违反原则（代码级硬约束）

## 定义
不可违反原则（代码级硬约束）

## 结构
#### 不可违反原则（代码级硬约束）

> 详见 `domains/finance/knowledge/constitution.md`。C1-C4 主要约束新架构兑换 [arch:fin-point-mall]。

| # | 原则 | 代码依据 |
|---|------|---------|
| C1 | 兑换请求必须幂等 | ExchangeOrderDomainService.submitExchange 中 requestId 唯一性校验 |
| C2 | 兑换事务必须保证最终一致（Saga 回滚） | SagaStateMachineFactory：创建单→扣库存→扣积分→发放→更新 |
| C3 | 库存扣减必须原子性（分片+预占） | StockSliceService |
| C4 | 不可取消的商品类型严格遵守 | ExchangeWareTypeEnum.canCancelExchange |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#不可违反原则（代码级硬约束）` |

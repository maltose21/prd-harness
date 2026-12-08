---
schema_version: 1
id: FINANCE-RULE-544
type: business-rule
title: product-scope · 关键历史决策
domain: finance
tags:
- product-scope
- 关键历史决策
- finance
- finance:product-scope.md#关键历史决策
summary: 关键历史决策
confidence: tentative
source_refs:
- domains/finance/knowledge/product-scope.md#关键历史决策
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:product-scope.md#关键历史决策
  legacy_type: section
  legacy_path: domains/finance/knowledge/product-scope.md
  legacy_line: 22
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 关键历史决策
  conclusion: 关键历史决策
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# product-scope · 关键历史决策

## 定义
关键历史决策

## 结构
#### 关键历史决策

- **拆出 fin-point-mall 新架构**：jd-sep 是全功能老架构（5637文件），兑换能力独立到 fin-point-mall 以便用 DDD+Saga 重构核心交易流程 [AI推断，待PM确认]
- **选择 Saga 而非 TCC**：兑换事务涉及积分/库存/订单/发放多步，Saga 允许最终一致性+自动回滚，适合长事务场景 [AI推断，待PM确认]
- **库存分片策略**：高并发场景下单一库存行锁竞争严重，采用分片预占+合并扣减 [AI推断，待PM确认]
- **ERP_SEP 混合订单类型禁用**：产品明确不允许使用此类型 [from:fin-point-mall代码注释]
- **非活动商品兑换已废弃**：当前仅支持活动商品兑换 [from:fin-point-mall代码 @Deprecated]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/product-scope.md#关键历史决策` |

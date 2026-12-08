---
schema_version: 1
id: COMMON-RULE-133
type: business-rule
title: thinking-patterns-framework · 十一、…
domain: common
tags:
- thinking-patterns-framework
- 十一、按需求类型的输出范式（好/坏对照）
- common
- common:thinking-patterns-framework.md#十一、按需求类型的输出范式（好/坏对照）
summary: 十一、按需求类型的输出范式（好/坏对照）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#十一、按需求类型的输出范式（好/坏对照）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#十一、按需求类型的输出范式（好/坏对照）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 399
  legacy_end_line: 402
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 十一、按需求类型的输出范式（好/坏对照）
  conclusion: 十一、按需求类型的输出范式（好/坏对照）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 十一、…

## 定义
十一、按需求类型的输出范式（好/坏对照）

## 结构
#### 十一、按需求类型的输出范式（好/坏对照）

> 2026-06-22 训练校准：下方示例用积分商城真实场景（兑换下单/积分库存扣减/商品列表/新老架构迁移）。输出形态要求（状态转移表/扣减顺序表/字段来源表 vs 散文）经验证领域通用。具体结构化块模板见 `domains/finance/templates/prd-domain-blocks.md`（库存治理表/传标矩阵/改单表等积分商城专属块）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#十一、按需求类型的输出范式（好/坏对照）` |

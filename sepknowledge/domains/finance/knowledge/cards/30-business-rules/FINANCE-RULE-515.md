---
schema_version: 1
id: FINANCE-RULE-515
type: business-rule
title: factor-index · 展示聚合
domain: finance
tags:
- factor-index
- 展示聚合
- finance
- finance:factor-index.md#展示聚合
summary: 展示聚合
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#展示聚合
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#展示聚合
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 87
  legacy_end_line: 94
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 展示聚合
  conclusion: 展示聚合
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 展示聚合

## 定义
展示聚合

## 结构
#### 展示聚合
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| DISP1-4 | 排序/分页/空态/部分失败降级 | 🔴 | 展示聚合 | 通用 |
| DISP5-10 | 首屏优先级+新鲜度容忍/分组/汇总vs明细/聚合实体/历史时限/多端 | 🟡 | 展示聚合 | 通用 |
| DISP11 判定型字段 | 可兑/库存紧张是判定非透传,回挂F1/M4 | 🟡 | 展示聚合 | 通用 |
| M10 字段来源 | 每字段标透传/加工/聚合 | 🔴 | 展示聚合 | 框架 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#展示聚合` |

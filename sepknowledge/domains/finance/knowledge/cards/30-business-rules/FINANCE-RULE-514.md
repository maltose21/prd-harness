---
schema_version: 1
id: FINANCE-RULE-514
type: business-rule
title: factor-index · 消费写/透传
domain: finance
tags:
- factor-index
- 消费写/透传
- finance
- finance:factor-index.md#消费写/透传
summary: 消费写/透传
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#消费写/透传
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#消费写/透传
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 69
  legacy_end_line: 77
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 消费写/透传
  conclusion: 消费写/透传
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 消费写/透传

## 定义
消费写/透传

## 结构
#### 消费写/透传
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| E6 幂等键 | 防重复扣减,重复请求返回(硬性) | 🔴 | 消费写 | 通用 |
| TR1-TR7 透传 | 透传vs加工/来源/缺值/新增字段/新老接口/调用方信息/下发差异 | 🟡 | 跨类型 | 通用 |
| TR8-TR10 下游传标 | 运费/免邮/渠道/设备标矩阵(身份×场景),误传致资损 | 🟡 | 消费写 | 域 |
| M9/M10/M11 协同 | 职责归属(含仓库)/透传vs加工/跨系统依赖 | 🟡 | 跨类型 | 框架 |
| MG1-MG7 迁移分工 | 逐条迁移/透传vs自取/切量探索臂/算法降级/配置先行/回退开关/对接状态 | 🟡 | 迁移overlay | 通用 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#消费写/透传` |

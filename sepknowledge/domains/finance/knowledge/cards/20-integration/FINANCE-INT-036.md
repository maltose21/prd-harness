---
schema_version: 1
id: FINANCE-INT-036
type: integration
title: factor-index · 集成/对接（INT,依赖外部系统★卡…
domain: finance
tags:
- factor-index
- 集成/对接（INT,依赖外部系统★卡中台
- finance
- finance:factor-index.md#集成/对接（INT,依赖外部系统★卡中台无)
summary: 集成/对接（INT,依赖外部系统★卡中台无)
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#集成/对接（INT,依赖外部系统★卡中台无)
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#集成/对接（INT,依赖外部系统★卡中台无)
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 78
  legacy_end_line: 86
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 集成/对接（INT,依赖外部系统★卡…

## 定义
集成/对接（INT,依赖外部系统★卡中台无)

## 结构
#### 集成/对接（INT,依赖外部系统★卡中台无)
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| INT1 对外调用幂等键 | 外部写调用(扣款/发货)防重,重投重试只生效一次 | 🟡 | 集成(纯后端) | 域 |
| INT2 超时重试熔断 | 超时阈值/重试退避/连续失败熔断 | 🟡 | 集成(纯后端) | 域 |
| INT3 降级兜底 | 外部不可用时降级开关/默认值/拦截 | 🟡 | 集成(纯后端) | 域 |
| INT4 回调验签去重乱序 | 外部回调验签防伪/去重防重放/旧状态覆盖新态 | 🟡 | 集成(纯后端) | 域 |
| INT5 跨系统对账 | 与外部一致性对账/差异处理/以谁为准 | 🟡 | 集成(纯后端) | 域 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#集成/对接（INT,依赖外部系统★卡中台无)` |

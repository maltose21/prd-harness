---
schema_version: 1
id: FINANCE-RULE-516
type: business-rule
title: factor-index · 时间
domain: finance
tags:
- factor-index
- 时间
- finance
- finance:factor-index.md#时间
summary: 时间
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#时间
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#时间
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 95
  legacy_end_line: 101
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 时间
  conclusion: 时间
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 时间

## 定义
时间

## 结构
#### 时间
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| T1-T5 | 起算点/到期精确时间/到期行为/换算精度/提前提醒 | 🟡 | 跨类型(有效期) | 通用 |
| T6 定时触发 | 定时运营动作(库存追加/活动启停):幂等只执行一次/过期不补/触发时资源校验;周期化⚠️前沿 | 🟡 | 跨类型(调度) | 通用 |
| T7 批处理可靠性 | 漏跑补偿(过期不补vs补跑显式选)/backfill/断点续跑/SLO告警,补T6 | 🟡 | 跨类型(调度) | 通用 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#时间` |

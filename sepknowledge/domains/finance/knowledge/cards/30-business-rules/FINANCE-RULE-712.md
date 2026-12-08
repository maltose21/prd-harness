---
schema_version: 1
id: FINANCE-RULE-712
type: business-rule
title: writer-step-checklist · 通用高频坑（G1-…
domain: finance
tags:
- writer-step-checklist
- 通用高频坑（G1-G4）
- finance
- finance:writer-step-checklist.md#通用高频坑（G1-G4）
summary: 通用高频坑（G1-G4）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#通用高频坑（G1-G4）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#通用高频坑（G1-G4）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 117
  legacy_end_line: 122
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 通用高频坑（G1-G4）
  conclusion: 通用高频坑（G1-G4）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · 通用高频坑（G1-…

## 定义
通用高频坑（G1-G4）

## 结构
##### 通用高频坑（G1-G4）
- □ **G1 溯源核对位置**：每条 `[from:代码 §X]` / `[from:business-rules Rxxx]` 点进去确认该 section 真讲了这条，不是挂错邻近段
- □ **G2 边界符号对齐**：每个 ≥ > ≤ < 与代码来源逐字比对，BRD 与代码不一致则暴露标⚠️不自选一边（如库存阈值、限购上限、积分区间）
- □ **G3 取整方向写死**：算积分/比例/折扣处写死 向上/四舍五入/向下 + 到哪位 + ≥2举例，不只写"保留N位"（混合支付分摊、积分价折算高发）
- □ **G4 顺序依赖验证**：写"取第一个/最靠前/最近"前确认数据真有稳定顺序，无则改明确规则或标⚠️（多活动/多档位/多渠道择一）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#通用高频坑（G1-G4）` |

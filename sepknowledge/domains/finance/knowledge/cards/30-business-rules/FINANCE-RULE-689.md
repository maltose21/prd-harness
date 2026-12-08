---
schema_version: 1
id: FINANCE-RULE-689
type: business-rule
title: thinking-model-grading · DISP 展示治…
domain: finance
tags:
- thinking-model-grading
- DISP 展示治理（展示聚合类）
- finance
- finance:thinking-model-grading.md#DISP 展示治理（展示聚合类）
summary: DISP 展示治理（展示聚合类）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#DISP 展示治理（展示聚合类）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#DISP 展示治理（展示聚合类）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 153
  legacy_end_line: 160
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: DISP 展示治理（展示聚合类）
  conclusion: DISP 展示治理（展示聚合类）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · DISP 展示治…

## 定义
DISP 展示治理（展示聚合类）

## 结构
#### DISP 展示治理（展示聚合类）
- □ 排序规则明确（按什么排、是否可配置）
- □ 分页/加载策略
- □ 空状态展示（无数据/某类空/加载失败）
- □ **多源部分失败降级明确（硬性项：缺此项天花板为⚠️）**
- □ 每个展示字段标来源（透传/加工/聚合）
达标：4/5=✅ | 3/5=⚠️ | ≤2/5=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#DISP 展示治理（展示聚合类）` |

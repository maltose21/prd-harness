---
schema_version: 1
id: COMMON-RULE-043
type: business-rule
title: prd-process-rules · 3. 已有能力 diff（…
domain: common
tags:
- prd-process-rules
- 3. 已有能力 diff（Phase 1
- common
- common:prd-process-rules.md#3. 已有能力 diff（Phase 1 提取后）
summary: 3. 已有能力 diff（Phase 1 提取后）
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#3. 已有能力 diff（Phase 1 提取后）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#3. 已有能力 diff（Phase 1 提取后）
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 130
  legacy_end_line: 136
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 已有能力 diff（Phase 1 提取后）
  conclusion: 3. 已有能力 diff（Phase 1 提取后）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 3. 已有能力 diff（…

## 定义
3. 已有能力 diff（Phase 1 提取后）

## 结构
##### 3. 已有能力 diff（Phase 1 提取后）

读取 `applications/<module>/knowledge/business-rules.md` 的"业务规则"和"业务流程"，逐条比对：
- 已有相同能力 → 无需新增
- 已有能力的变体 → 标记"替代还是并行"
- 全新能力 → 标记新增

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#3. 已有能力 diff（Phase 1 提取后）` |

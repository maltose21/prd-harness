---
schema_version: 1
id: COMMON-RULE-047
type: business-rule
title: prd-process-rules · 6. PM 纠正后回溯重验
domain: common
tags:
- prd-process-rules
- 6. PM 纠正后回溯重验
- common
- common:prd-process-rules.md#6. PM 纠正后回溯重验
summary: 6. PM 纠正后回溯重验
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#6. PM 纠正后回溯重验
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#6. PM 纠正后回溯重验
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 149
  legacy_end_line: 154
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. PM 纠正后回溯重验
  conclusion: 6. PM 纠正后回溯重验
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 6. PM 纠正后回溯重验

## 定义
6. PM 纠正后回溯重验

## 结构
##### 6. PM 纠正后回溯重验

当 PM 对交叉验证结果做出纠正（如"该能力已迁移到新架构"），必须：
1. 回溯检查：其他需求项中是否有基于同一假设做出的判断
2. 如有 → 重新验证并更新标记
3. 将 PM 纠正记录到 `process/decisions.md`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#6. PM 纠正后回溯重验` |

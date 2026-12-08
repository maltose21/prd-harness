---
schema_version: 1
id: FINANCE-INT-039
type: integration
title: thinking-model-grading · M1 按调用场景…
domain: finance
tags:
- thinking-model-grading
- M1 按调用场景独立拆分
- finance
- finance:thinking-model-grading.md#M1 按调用场景独立拆分
summary: M1 按调用场景独立拆分
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M1 按调用场景独立拆分
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M1 按调用场景独立拆分
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 8
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M1 按调用场景…

## 定义
M1 按调用场景独立拆分

## 结构
#### M1 按调用场景独立拆分
- □ 识别了所有调用入口（≥2个）
- □ 每个入口有独立的功能点描述
- □ 差异参数用括号标注（不写"同上"）
- □ 场景间接力关系有说明（如商详→兑换页带参）
达标：4/4=✅ | 3/4=⚠️ | ≤2/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M1 按调用场景独立拆分` |

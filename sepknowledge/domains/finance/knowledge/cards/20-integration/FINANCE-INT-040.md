---
schema_version: 1
id: FINANCE-INT-040
type: integration
title: thinking-model-grading · M2 按调用时序…
domain: finance
tags:
- thinking-model-grading
- M2 按调用时序拆分
- finance
- finance:thinking-model-grading.md#M2 按调用时序拆分
summary: M2 按调用时序拆分
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M2 按调用时序拆分
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M2 按调用时序拆分
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 15
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M2 按调用时序…

## 定义
M2 按调用时序拆分

## 结构
#### M2 按调用时序拆分
- □ 识别了多次调用的时序
- □ 每次调用独立描述入参/校验/返回值
- □ "不适用"的规则用标注而非省略
- □ 两次调用的衔接关系有说明
达标：3/4=✅ | 2/4=⚠️ | ≤1/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M2 按调用时序拆分` |

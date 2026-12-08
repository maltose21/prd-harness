---
schema_version: 1
id: COMMON-RULE-032
type: business-rule
title: prd-process-rules · 边界和异常（重点）
domain: common
tags:
- prd-process-rules
- 边界和异常（重点）
- common
- common:prd-process-rules.md#边界和异常（重点）
summary: 边界和异常（重点）
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#边界和异常（重点）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#边界和异常（重点）
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 34
  legacy_end_line: 42
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 边界和异常（重点）
  conclusion: 边界和异常（重点）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 边界和异常（重点）

## 定义
边界和异常（重点）

## 结构
##### 边界和异常（重点）

边界条件、异常场景、降级策略先走自决优先闸：
- 代码事实、知识库定论、已定决策的必然后果能推导出的，直接定稿并标注依据。
- UX/页面/默认值/提示方式等体验决策，按“体验 + 功能完整性 + 最小改动”自己拍。
- 只有答案真取决于 PM 主观意图或外部业务优先级、且错了会导致大返工的，才进入候选 `[产品]` 问题；进入后仍受“全流程只问 1 个最关键问题”约束。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#边界和异常（重点）` |

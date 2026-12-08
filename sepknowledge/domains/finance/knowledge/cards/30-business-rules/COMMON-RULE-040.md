---
schema_version: 1
id: COMMON-RULE-040
type: business-rule
title: prd-process-rules · 五、过程记录
domain: common
tags:
- prd-process-rules
- 五、过程记录
- common
- common:prd-process-rules.md#五、过程记录
summary: 五、过程记录
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#五、过程记录
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#五、过程记录
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 103
  legacy_end_line: 110
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、过程记录
  conclusion: 五、过程记录
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 五、过程记录

## 定义
五、过程记录

## 结构
#### 五、过程记录

每次分析 session 保留完整交互链路（`process/log.md`）：
- 追问 → 回答 → 系统推断 → PM 确认/纠正
- 从确认/纠正中提取可复用规则（经 PM 确认后写入 learned-rules）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#五、过程记录` |

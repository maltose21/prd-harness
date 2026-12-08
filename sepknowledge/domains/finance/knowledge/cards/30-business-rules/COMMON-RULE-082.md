---
schema_version: 1
id: COMMON-RULE-082
type: business-rule
title: requirements-dimensions · 排除声明
domain: common
tags:
- requirements-dimensions
- 排除声明
- common
- common:requirements-dimensions.md#排除声明
summary: 排除声明
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#排除声明
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#排除声明
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 99
  legacy_end_line: 106
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 排除声明
  conclusion: 排除声明
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 排除声明

## 定义
排除声明

## 结构
#### 排除声明

以下组合明确不在本PRD范围（附来源）：
- 组合X：{排除原因} [来源:xxx]
```

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#排除声明` |

---
schema_version: 1
id: COMMON-RULE-079
type: business-rule
title: requirements-dimensions · 五、维度分解输…
domain: common
tags:
- requirements-dimensions
- 五、维度分解输出格式（requireme
- common
- common:requirements-dimensions.md#五、维度分解输出格式（requirements-decomposition）
summary: 五、维度分解输出格式（requirements-decomposition）
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#五、维度分解输出格式（requirements-decomposition）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#五、维度分解输出格式（requirements-decomposition）
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 81
  legacy_end_line: 85
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、维度分解输出格式（requirements-decomposition）
  conclusion: 五、维度分解输出格式（requirements-decomposition）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 五、维度分解输…

## 定义
五、维度分解输出格式（requirements-decomposition）

## 结构
#### 五、维度分解输出格式（requirements-decomposition）

BRD 充分性评估通过后，输出维度分解：

```markdown

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#五、维度分解输出格式（requirements-decomposition）` |

---
schema_version: 1
id: COMMON-RULE-127
type: business-rule
title: thinking-patterns-framework · 八、颗…
domain: common
tags:
- thinking-patterns-framework
- 八、颗粒度等级公式（按需求类型路由）
- common
- common:thinking-patterns-framework.md#八、颗粒度等级公式（按需求类型路由）
summary: 八、颗粒度等级公式（按需求类型路由）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#八、颗粒度等级公式（按需求类型路由）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#八、颗粒度等级公式（按需求类型路由）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 345
  legacy_end_line: 353
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 八、颗粒度等级公式（按需求类型路由）
  conclusion: 八、颗粒度等级公式（按需求类型路由）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 八、颗…

## 定义
八、颗粒度等级公式（按需求类型路由）

## 结构
#### 八、颗粒度等级公式（按需求类型路由）

完整 A/B/C 判定见 `domains/finance/knowledge/thinking-model-checklist.md`。各类型 A 级必要模式组合见 `domains/finance/knowledge/requirement-type-spines.md` §四。

**降级条件**：N4(前后一致性)出现实质性矛盾时，等级自动降一档。
**致命组合**：M16模糊复用 + M4不完整 = 几乎必定返工。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#八、颗粒度等级公式（按需求类型路由）` |

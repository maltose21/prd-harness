---
schema_version: 1
id: COMMON-RULE-131
type: business-rule
title: thinking-patterns-framework · M16…（2）
domain: common
tags:
- thinking-patterns-framework
- M16 复用检查清单模板
- common
- common:thinking-patterns-framework.md#M16 复用检查清单模板
summary: M16 复用检查清单模板
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#M16 复用检查清单模板
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#M16 复用检查清单模板
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 377
  legacy_end_line: 386
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M16 复用检查清单模板
  conclusion: M16 复用检查清单模板
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M16…（2）

## 定义
M16 复用检查清单模板

## 结构
##### M16 复用检查清单模板
```
> 以下规则复用 [来源功能名称]，逐条确认：
> - ✅ [规则1] —原XX逻辑，无差异
> - ⚠️ [规则2] —原XX逻辑，差异：[具体差异]
> - 🆕 [规则3] — 新增，原逻辑无此规则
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
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M16 复用检查清单模板` |

---
schema_version: 1
id: COMMON-RULE-123
type: business-rule
title: thinking-patterns-framework · M16…
domain: common
tags:
- thinking-patterns-framework
- 'M16: 复用声明精确引用'
- common
- 'common:thinking-patterns-framework.md#M16: 复用声明精确引用'
summary: 'M16: 复用声明精确引用'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M16: 复用声明精确引用'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M16: 复用声明精确引用'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 287
  legacy_end_line: 300
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M16: 复用声明精确引用'
  conclusion: 'M16: 复用声明精确引用'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M16…

## 定义
M16: 复用声明精确引用

## 结构
##### M16: 复用声明精确引用

**触发**：新功能部分逻辑与已有相同

**PM 应展开**：复用哪个具体逻辑？全部还是部分？差异点？

**颗粒度标准**：每条复用标注"—原X逻辑"，差异单独说明。不写"类似X"。

**生成时自问**：写"复用"时，研发能准确定位到是哪个功能的哪条规则吗？

**实践发现**：这是 PM 最薄弱的模式。"同现有""保持不变"是模糊复用的头号质量风险。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M16: 复用声明精确引用` |

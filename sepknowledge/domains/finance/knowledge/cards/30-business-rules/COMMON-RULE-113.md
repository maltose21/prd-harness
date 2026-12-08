---
schema_version: 1
id: COMMON-RULE-113
type: business-rule
title: thinking-patterns-framework · M7:…
domain: common
tags:
- thinking-patterns-framework
- 'M7: 条件分支树 — 分群×区间的完整'
- common
- 'common:thinking-patterns-framework.md#M7: 条件分支树 — 分群×区间的完整映射'
summary: 'M7: 条件分支树 — 分群×区间的完整映射'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M7: 条件分支树 — 分群×区间的完整映射'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M7: 条件分支树 — 分群×区间的完整映射'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 155
  legacy_end_line: 170
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M7: 条件分支树 — 分群×区间的完整映射'
  conclusion: 'M7: 条件分支树 — 分群×区间的完整映射'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M7:…

## 定义
M7: 条件分支树 — 分群×区间的完整映射

## 结构
##### M7: 条件分支树 — 分群×区间的完整映射

**触发**：推荐/策略逻辑涉及条件分支

**PM 应展开**：分群维度？每个组合的结果？区间边界（左闭右开？）？超出所有区间的行为？

**颗粒度标准**：区间用数学符号 [5,50)，边界点给具体示例。"超出→不处理"必须显式写出。

**生成时自问**：所有分支组合穷尽了吗？边界值归哪个分支？有没有漏掉的"else"？

**实践发现**：
- 用"场景表+每行一个例子"替代纯数学映射——**归纳式**（从例子到规则）
- 分支树支持**渐进构建**——首版建骨架，迭代版填数值和边界

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M7: 条件分支树 — 分群×区间的完整映射` |

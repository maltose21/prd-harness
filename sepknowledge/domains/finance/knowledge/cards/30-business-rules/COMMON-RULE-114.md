---
schema_version: 1
id: COMMON-RULE-114
type: business-rule
title: thinking-patterns-framework · M8:…
domain: common
tags:
- thinking-patterns-framework
- 'M8: 新旧对照表'
- common
- 'common:thinking-patterns-framework.md#M8: 新旧对照表'
summary: 'M8: 新旧对照表'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M8: 新旧对照表'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M8: 新旧对照表'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 171
  legacy_end_line: 190
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M8: 新旧对照表'
  conclusion: 'M8: 新旧对照表'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M8:…

## 定义
M8: 新旧对照表

## 结构
##### M8: 新旧对照表

**触发**：对已有策略进行修改

**PM 应展开**：现有规则完整复述、新规则改了哪里、触发条件区别、**共存还是替代（必填！）**

**颗粒度标准**："现有规则 | 新规则"两列对照，逐条分行。必须写清新旧规则是完全替代、灰度共存还是AB实验。

**生成时自问**：现有规则我完整复述了吗？新旧同时存在时怎么办？

**三种变更可视化**：

| 方式 | 适用场景 | 特征 |
|------|---------|------|
| 表格两列对照 | 规则内容变更 | 各自完整，最理想 |
| Inline 修订 | 小改动 | 删除线=旧 →后=新，嵌入正文 |
| 职责迁移表 | 执行主体变更 | 规则不变但"谁做"变了 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M8: 新旧对照表` |

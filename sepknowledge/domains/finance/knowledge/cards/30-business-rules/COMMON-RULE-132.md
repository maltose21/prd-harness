---
schema_version: 1
id: COMMON-RULE-132
type: business-rule
title: thinking-patterns-framework · 十、新…
domain: common
tags:
- thinking-patterns-framework
- 十、新发现维度（功能点级）
- common
- common:thinking-patterns-framework.md#十、新发现维度（功能点级）
summary: 十、新发现维度（功能点级）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#十、新发现维度（功能点级）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#十、新发现维度（功能点级）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 387
  legacy_end_line: 398
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 十、新发现维度（功能点级）
  conclusion: 十、新发现维度（功能点级）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 十、新…

## 定义
十、新发现维度（功能点级）

## 结构
#### 十、新发现维度（功能点级）

| # | 维度 | 含义 | 价值 |
|---|------|------|------|
| N1 | 规则封闭性 | 所有分支都有终态（不能有悬空的 if 没有 else） | 防止研发遗漏分支 |
| N2 | 上下文裁剪 | 同一规则在不同上下文的适用性标注（用❗和删除线） | 防止跨场景错误复用 |
| N3 | 决策过程分离 | 讨论过程不应外泄到最终规则描述中 | 提升可读性 |
| N4 | 前后一致性 | 同一文档内同一规则的多次描述必须一致 | 防止研发困惑 |
| N5 | 完整度声明 | 显式标注功能点状态：完整/讨论中/待补充 | 管理预期 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#十、新发现维度（功能点级）` |

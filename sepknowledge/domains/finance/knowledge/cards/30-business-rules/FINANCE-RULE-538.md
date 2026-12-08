---
schema_version: 1
id: FINANCE-RULE-538
type: business-rule
title: prd-process-rules-domain · 一、架构路由…
domain: finance
tags:
- prd-process-rules-domain
- 一、架构路由补充规则（对应通用 §一）
- finance
- finance:prd-process-rules-domain.md#一、架构路由补充规则（对应通用 §一）
summary: 一、架构路由补充规则（对应通用 §一）
confidence: tentative
source_refs:
- domains/finance/knowledge/prd-process-rules-domain.md#一、架构路由补充规则（对应通用 §一）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:prd-process-rules-domain.md#一、架构路由补充规则（对应通用 §一）
  legacy_type: section
  legacy_path: domains/finance/knowledge/prd-process-rules-domain.md
  legacy_line: 10
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、架构路由补充规则（对应通用 §一）
  conclusion: 一、架构路由补充规则（对应通用 §一）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules-domain · 一、架构路由…

## 定义
一、架构路由补充规则（对应通用 §一）

## 结构
#### 一、架构路由补充规则（对应通用 §一）

当问题涉及 jd-sep 和 fin-point-mall 交叉的技术约束时：
- 功能归属不明确 → `🏗️ 架构决策`（需要明确落在哪个系统）
- 已有架构原则可判定 → 直接引用 `domains/finance/knowledge/architecture/capability-map.md` 标注归属
- 新老系统切换期的兼容性问题 → `🔧 待产研讨论` + `🏗️ 架构决策` 双标记

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/prd-process-rules-domain.md#一、架构路由补充规则（对应通用 §一）` |

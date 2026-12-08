---
schema_version: 1
id: FINANCE-RULE-522
type: business-rule
title: gap-judgment · 一、判定的三档输出（每个需求点必须落…
domain: finance
tags:
- gap-judgment
- 一、判定的三档输出（每个需求点必须落一档
- finance
- finance:gap-judgment.md#一、判定的三档输出（每个需求点必须落一档）
summary: 一、判定的三档输出（每个需求点必须落一档）
confidence: tentative
source_refs:
- domains/finance/knowledge/gap-judgment.md#一、判定的三档输出（每个需求点必须落一档）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:gap-judgment.md#一、判定的三档输出（每个需求点必须落一档）
  legacy_type: section
  legacy_path: domains/finance/knowledge/gap-judgment.md
  legacy_line: 11
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、判定的三档输出（每个需求点必须落一档）
  conclusion: 一、判定的三档输出（每个需求点必须落一档）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# gap-judgment · 一、判定的三档输出（每个需求点必须落…

## 定义
一、判定的三档输出（每个需求点必须落一档）

## 结构
#### 一、判定的三档输出（每个需求点必须落一档）

| 档位 | 含义 | 后续动作 | 必须附带 |
|------|------|---------|---------|
| **复用** | 现状已有能力直接满足诉求 | 不走 /design，直接 /draft | **指出复用哪个业务能力** + 证据编号；原始类名/枚举/服务名 + file:line 写入 `docs/prd/<id>/process/gap-evidence-v{N}.md` |
| **配置/展示** | 配置项/字段级可解决，无需改模型 | 不走 /design，直接 /draft | 指出配置项的业务位置（运营端/商家端/前台展示位）+ 证据编号；原始字段/页面/代码锚点写入 `process/gap-evidence-v{N}.md` |
| **要改底层** | 数据模型/接口/新服务改动，gap 真实存在 | **标 `🔧 建议走 /design`** | 说清 gap 是什么（差哪个维度/字段/能力） |

**判定不是二值（做/不做），是三档**——大量"看起来要开发"的需求，深查后落在"复用"或"配置"。**判定的首要价值是防过度设计**（挡住"其实有现成解法"的需求走进 design 白造轮子）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/gap-judgment.md#一、判定的三档输出（每个需求点必须落一档）` |

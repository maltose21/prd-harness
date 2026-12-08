---
schema_version: 1
id: FINANCE-RULE-696
type: business-rule
title: writer-step-checklist
domain: finance
tags:
- writer-step-checklist
- 执行质量自检清单
- 在每个
- 执行完后自我检查
- 对照
- 因子编号
- 先判需求类型
- 决策类
summary: Writer Step 0-7 执行质量自检清单 Writer 在每个 Step 执行完后自我检查。对照 thinking-factors 因子编号。 先判需求类型 （决策类/状态流转类/消费写类/展示聚合类，见 domains/finance/knowledge/requirement-type-spines.md…
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 1
  legacy_end_line: 8
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: Writer Step 0-7 执行质量自检清单 Writer 在每个 Step 执行完后自我检查。对照 thinking-factors 因子编号。 先判需求类型 （决策类/状态流转类/消费写类/展示聚合类，见 domains/finance/knowledge/requirement-type-spines.md…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist

## 定义
Writer Step 0-7 执行质量自检清单 Writer 在每个 Step 执行完后自我检查。对照 thinking-factors 因子编号。 先判需求类型 （决策类/状态流转类/消费写类/展示聚合类，见 domains/finance/knowledge/requirement-type-spines.md…

## 结构
### Writer Step 0-7 执行质量自检清单

> Writer 在每个 Step 执行完后自我检查。对照 thinking-factors 因子编号。
> **先判需求类型**（决策类/状态流转类/消费写类/展示聚合类，见 `domains/finance/knowledge/requirement-type-spines.md`），Step 2-3 按类型走不同自检。
> 词汇已适配积分商城。双架构归属在 Step 5 强制检查。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#文件引言` |

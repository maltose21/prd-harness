---
schema_version: 1
id: FINANCE-RULE-552
type: business-rule
title: requirement-analysis-spines · 六、与…
domain: finance
tags:
- requirement-analysis-spines
- 六、与建构视角的接力
- finance
- finance:requirement-analysis-spines.md#六、与建构视角的接力
summary: 六、与建构视角的接力
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#六、与建构视角的接力
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-analysis-spines.md#六、与建构视角的接力
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 65
  legacy_end_line: 73
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、与建构视角的接力
  conclusion: 六、与建构视角的接力
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-analysis-spines · 六、与…

## 定义
六、与建构视角的接力

## 结构
#### 六、与建构视角的接力

| 阶段 | 视角 | 文件 |
|------|------|------|
| Phase 0 需求刚提 | **证伪**（哪里会塌）| 本文件 |
| Phase 1-2 写 PRD | **建构**（该写什么）| `requirement-type-spines.md`（骨架路由）+ `writer-step-checklist.md`（Step 自检）|
| Phase 2 evaluate | **验证**（写全没有）| `thinking-model-checklist.md`（Reviewer D7）|

三视角同源于 22 类因子族，只是切入时机不同：本库在需求入口拦，spines 在撰写时建，checklist 在交稿前验。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-analysis-spines.md#六、与建构视角的接力` |

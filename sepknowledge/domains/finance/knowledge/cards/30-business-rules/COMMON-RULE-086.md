---
schema_version: 1
id: COMMON-RULE-086
type: business-rule
title: source-annotation-standard
domain: common
tags:
- source-annotation-standard
- 溯源标注规范
- 和知识库中每个字段必须标注来源
- 是交付版正文
- 必须去掉
- 阶段的来源
- 置信度标注
- 通过同一
summary: 溯源标注规范 draft PRD 和知识库中每个字段必须标注来源；deliver/final.md 是交付版正文，必须去掉 draft 阶段的来源/置信度标注。/harvest 通过同一 PRD 工作区的 draft/design/extract/review
  过程证据恢复来源链，不要求终版正文保留 [from:] 。
confidence: tentative
source_refs:
- common/knowledge/source-annotation-standard.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:source-annotation-standard.md
  legacy_type: section
  legacy_path: common/knowledge/source-annotation-standard.md
  legacy_line: 1
  legacy_end_line: 4
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 溯源标注规范 draft PRD 和知识库中每个字段必须标注来源；deliver/final.md 是交付版正文，必须去掉 draft 阶段的来源/置信度标注。/harvest 通过同一 PRD 工作区的 draft/design/extract/review
    过程证据恢复来源链，不要求终版正文保留 [from:] 。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# source-annotation-standard

## 定义
溯源标注规范 draft PRD 和知识库中每个字段必须标注来源；deliver/final.md 是交付版正文，必须去掉 draft 阶段的来源/置信度标注。/harvest 通过同一 PRD 工作区的 draft/design/extract/review 过程证据恢复来源链，不要求终版正文保留 [from:] 。

## 结构
### 溯源标注规范

> draft PRD 和知识库中每个字段必须标注来源；deliver/final.md 是交付版正文，必须去掉 draft 阶段的来源/置信度标注。/harvest 通过同一 PRD 工作区的 draft/design/extract/review 过程证据恢复来源链，不要求终版正文保留 `[from:]`。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/source-annotation-standard.md#文件引言` |

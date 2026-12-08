---
schema_version: 1
id: COMMON-RULE-087
type: business-rule
title: source-annotation-standard · 阶段边界
domain: common
tags:
- source-annotation-standard
- 阶段边界
- common
- common:source-annotation-standard.md#阶段边界
summary: 阶段边界
confidence: tentative
source_refs:
- common/knowledge/source-annotation-standard.md#阶段边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:source-annotation-standard.md#阶段边界
  legacy_type: section
  legacy_path: common/knowledge/source-annotation-standard.md
  legacy_line: 5
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 阶段边界
  conclusion: 阶段边界
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# source-annotation-standard · 阶段边界

## 定义
阶段边界

## 结构
#### 阶段边界

| 阶段/文件 | 来源处理 |
|-----------|----------|
| `docs/prd/*/draft/v*.md` | 每条业务规则、边界、异常保留 `[from:]`/`[来源:]`/`[ref:]`，或 `⚠️ [代拍决策:产品]`，全流程唯一产品问题才用 `⚠️ [需确认:产品]` |
| `docs/prd/*/draft/*.reasoning.md` | 可记录类型判定、架构归属、证据链和 file:line；Reviewer 第二阶段使用，deliver 不读 |
| `docs/prd/*/design/*.reasoning.md` | 可使用 file:line 级代码证据、推测、研发盲区三态；只供方案评审和 harvest 证据链使用 |
| `docs/prd/*/deliver/final.md` | 零 `[from:]`/`[source:]`/`[来源:]`/`[出处:]`/`[依据:]`/`[参考:]`/`[ref:]`（含对应全角 `【】` 写法）、零置信度/推测/推断/过期知识待复核/代拍/产品待确认标记；只保留业务结论、风险处置和待确认事项 |
| 知识库文件 | 写入时必须有 `[来源:...]` 与确认状态；来源可指向 PRD 终版 + 过程证据包 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/source-annotation-standard.md#阶段边界` |

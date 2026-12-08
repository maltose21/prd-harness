---
schema_version: 1
id: COMMON-RULE-052
type: business-rule
title: 'prd-standard · L0-1: 模板章节完整'
domain: common
tags:
- prd-standard
- 'L0-1: 模板章节完整'
- common
- 'common:prd-standard.md#L0-1: 模板章节完整'
summary: 'L0-1: 模板章节完整'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L0-1: 模板章节完整'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L0-1: 模板章节完整'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 26
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L0-1: 模板章节完整'
  conclusion: 'L0-1: 模板章节完整'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L0-1: 模板章节完整

## 定义
L0-1: 模板章节完整

## 结构
##### L0-1: 模板章节完整
- **规则**：按 `process/route.json` 选结构，正文背景、字段／功能与规则、验收存在且非空；仅返回字段不要求§0～§11。新增交互／复杂规则保留真实命中的状态、补偿、风险和未决项。分析、蓝图、架构与迭代状态存reasoning／process，不能因正文裁剪而漏留过程证据。
- **验证方式**：检查必要标题及正文非空，再按主类型、写作分支和实际职责核命中结构；不以全文标题数量判质量。
- **边界条件**：`return-fields` 可用三个章节；未新增UI不要求§3A，空的非功能／待确认不补“无”凑章节。
- **不满足时**：返回 Writer 补全

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L0-1: 模板章节完整` |

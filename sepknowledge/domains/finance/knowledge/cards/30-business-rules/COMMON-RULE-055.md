---
schema_version: 1
id: COMMON-RULE-055
type: business-rule
title: 'prd-standard · L0-5: 架构定位存在'
domain: common
tags:
- prd-standard
- 'L0-5: 架构定位存在'
- common
- 'common:prd-standard.md#L0-5: 架构定位存在'
summary: 'L0-5: 架构定位存在'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L0-5: 架构定位存在'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L0-5: 架构定位存在'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 55
  legacy_end_line: 62
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L0-5: 架构定位存在'
  conclusion: 'L0-5: 架构定位存在'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L0-5: 架构定位存在

## 定义
L0-5: 架构定位存在

## 结构
##### L0-5: 架构定位存在
- **规则**：每个功能点有明确架构归属；短稿可存同版本reasoning，不强制正文§0和逐点重复架构。
- **验证方式**：核正文或同版本reasoning的功能点归属均可定位；Reviewer阶段1独立判归属，阶段2才对照reasoning。
- **边界条件**：仅涉及单仓库时可写"仅 fin-point-mall"
- **不满足时**：返回 Writer 补充

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L0-5: 架构定位存在` |

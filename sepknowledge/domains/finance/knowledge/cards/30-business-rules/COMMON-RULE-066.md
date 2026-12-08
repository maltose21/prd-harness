---
schema_version: 1
id: COMMON-RULE-066
type: business-rule
title: 'prd-standard · L2-2: 无 KB 遗漏'
domain: common
tags:
- prd-standard
- 'L2-2: 无 KB 遗漏'
- common
- 'common:prd-standard.md#L2-2: 无 KB 遗漏'
summary: 'L2-2: 无 KB 遗漏'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L2-2: 无 KB 遗漏'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L2-2: 无 KB 遗漏'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 146
  legacy_end_line: 151
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L2-2: 无 KB 遗漏'
  conclusion: 'L2-2: 无 KB 遗漏'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L2-2: 无 KB 遗漏

## 定义
L2-2: 无 KB 遗漏

## 结构
##### L2-2: 无 KB 遗漏
- **规则**：Core KB 中与本需求相关的模块知识，在 PRD 中有对应覆盖
- **验证方式**：Reviewer 读取相关模块文件，检查 PRD 是否遗漏重要能力
- **边界条件**：与本次需求无关的模块能力不算遗漏
- **不满足时**：降级 — 在 §7 添加遗漏提醒

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L2-2: 无 KB 遗漏` |

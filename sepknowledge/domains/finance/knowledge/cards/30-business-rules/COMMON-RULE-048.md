---
schema_version: 1
id: COMMON-RULE-048
type: business-rule
title: prd-standard
domain: common
tags:
- prd-standard
- 质量标准
- 机器可验证
- 积分商城
- 的三层质量标准
- 每条规则的判定为
- 不依赖主观评价
- common
summary: PRD 质量标准（机器可验证） 积分商城 PRD 的三层质量标准。每条规则的判定为 pass/fail/not-applicable，不依赖主观评价。
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 1
  legacy_end_line: 4
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: PRD 质量标准（机器可验证） 积分商城 PRD 的三层质量标准。每条规则的判定为 pass/fail/not-applicable，不依赖主观评价。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard

## 定义
PRD 质量标准（机器可验证） 积分商城 PRD 的三层质量标准。每条规则的判定为 pass/fail/not-applicable，不依赖主观评价。

## 结构
### PRD 质量标准（机器可验证）

> 积分商城 PRD 的三层质量标准。每条规则的判定为 pass/fail/not-applicable，不依赖主观评价。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#文件引言` |

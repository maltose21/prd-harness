---
schema_version: 1
id: COMMON-RULE-037
type: business-rule
title: prd-process-rules · 过期检查
domain: common
tags:
- prd-process-rules
- 过期检查
- common
- common:prd-process-rules.md#过期检查
summary: 过期检查
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#过期检查
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#过期检查
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 72
  legacy_end_line: 77
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 过期检查
  conclusion: 过期检查
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 过期检查

## 定义
过期检查

## 结构
##### 过期检查

过期代码／架构／前端资料仅作待复核线索；现状结论按项目 `~/jd-repos/<repo>` 的 `origin/release` 补证并记录commit和已读范围，不只看master或冻结.repos副本。产品规则按自决闸留默认与依据。补证用于本次流程，不自动写知识库；入库另行确认。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#过期检查` |

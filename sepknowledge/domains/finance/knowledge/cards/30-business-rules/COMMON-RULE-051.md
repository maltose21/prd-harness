---
schema_version: 1
id: COMMON-RULE-051
type: business-rule
title: prd-standard · L0 检查项（结构+硬约束）
domain: common
tags:
- prd-standard
- L0 检查项（结构+硬约束）
- common
- common:prd-standard.md#L0 检查项（结构+硬约束）
summary: L0 检查项（结构+硬约束）
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#L0 检查项（结构+硬约束）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md#L0 检查项（结构+硬约束）
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 22
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: L0 检查项（结构+硬约束）
  conclusion: L0 检查项（结构+硬约束）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L0 检查项（结构+硬约束）

## 定义
L0 检查项（结构+硬约束）

## 结构
#### L0 检查项（结构+硬约束）

仅返回字段是展示聚合类下的写作分支，不新增主类型。L0-2、L1-6的通用检查核字段含义／来源、返回条件、空值／异常／兼容及验收；排序、分页、页面降级仅在本方真实改动涉及多源展示时适用。不得机械套外部页面或五类后端overlay。审核是否有效、用户内容接受、产研评审状态分别记录；L0/L1/L2不等于产研评审通过。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L0 检查项（结构+硬约束）` |

---
schema_version: 1
id: COMMON-RULE-061
type: business-rule
title: 'prd-standard · L1-6: 按类型的核心输出块成结构…'
domain: common
tags:
- prd-standard
- 'L1-6: 按类型的核心输出块成结构（非'
- common
- 'common:prd-standard.md#L1-6: 按类型的核心输出块成结构（非散文）'
summary: 'L1-6: 按类型的核心输出块成结构（非散文）'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-6: 按类型的核心输出块成结构（非散文）'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-6: 按类型的核心输出块成结构（非散文）'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 95
  legacy_end_line: 104
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-6: 按类型的核心输出块成结构（非散文）'
  conclusion: 'L1-6: 按类型的核心输出块成结构（非散文）'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-6: 按类型的核心输出块成结构…

## 定义
L1-6: 按类型的核心输出块成结构（非散文）

## 结构
##### L1-6: 按类型的核心输出块成结构（非散文）
- **规则**：非决策类功能点的核心内容必须以**结构化形态**（表格/状态转移列表）输出，不能埋在散文里：
  - 状态流转类：有状态转移表（每行：状态 | 触发事件 | 下一状态 | 是否终态 | 失败去向），不是一句话"A→B→C"
  - 消费写类：有幂等键说明 + 扣减顺序表（多资源时）
  - 展示聚合类：有字段来源表（字段 | 来源系统 | 透传/加工） + 降级矩阵（场景 | 空态 | 部分失败）
  - 迁移/分工 overlay（含 jd-sep↔fin-point-mall）：有职责分工表（规则 | 负责系统 | 变更）
- **验证方式**：Reviewer 检查对应类型的结构化块是否存在且非散文
- **边界条件**：决策类功能点不要求状态转移表；单状态/无分支的简单流程可用文字+理由
- **不满足时降级**：Writer 将散文改写为结构化表格；无法结构化的标 `⚠️ [结构待补]`，L1 降级提醒

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-6: 按类型的核心输出块成结构（非散文）` |

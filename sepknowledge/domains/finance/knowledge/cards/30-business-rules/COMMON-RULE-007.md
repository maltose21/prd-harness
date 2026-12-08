---
schema_version: 1
id: COMMON-RULE-007
type: business-rule
title: action-entry-path-matrix · 三、来源（外…
domain: common
tags:
- action-entry-path-matrix
- 三、来源（外部设计范式，判据的理论依据）
- common
- common:action-entry-path-matrix.md#三、来源（外部设计范式，判据的理论依据）
summary: 三、来源（外部设计范式，判据的理论依据）
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#三、来源（外部设计范式，判据的理论依据）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md#三、来源（外部设计范式，判据的理论依据）
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 65
  legacy_end_line: 71
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、来源（外部设计范式，判据的理论依据）
  conclusion: 三、来源（外部设计范式，判据的理论依据）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix · 三、来源（外…

## 定义
三、来源（外部设计范式，判据的理论依据）

## 结构
#### 三、来源（外部设计范式，判据的理论依据）

本矩阵"为什么要按四动作切"不是拍脑袋，对齐三条公认范式：

1. **CRUD**（Create/Read/Update/Delete）——数据类功能的四个基本操作。本表的建/查/改/撤即 CRUD 的用户动作投影，每个操作都是独立入口而非一个动作的附属。https://en.wikipedia.org/wiki/Create,_read,_update_and_delete
2. **Jakob Nielsen — Visibility of System Status**（十大可用性启发之首）——系统须让用户随时看到"发生了什么"，"查看执行结果"是独立的一等需求，不是创建的尾巴。https://www.nngroup.com/articles/ten-usability-heuristics/
3. **Nielsen — User Control and Freedom / Match between system and real world**——用户按自己的动作意图（我要"查"、我要"撤"）寻找入口，入口组织须匹配动作，而非匹配系统的创建流程。批量动作挂单条齿轮即违此原则。https://www.nngroup.com/articles/ten-usability-heuristics/

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#三、来源（外部设计范式，判据的理论依据）` |

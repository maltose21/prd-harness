---
schema_version: 1
id: COMMON-RULE-008
type: business-rule
title: backend-logic-checklists
domain: common
tags:
- backend-logic-checklists
- 纯后端逻辑完整性对照表
- 无页面变更需求的审查单一真相源
- 为什么存在
- 只对
- 有页面的写操作
- 设计了完整清单
- 其余类型走到
summary: 纯后端逻辑完整性对照表（无页面变更需求的审查单一真相源） 为什么存在 ： interaction-path-matrix.md 只对"有页面的写操作"设计了完整清单（7 帧）。其余类型走到 completeness-checker
  F 维会命中「纯后端标⚠️无页面变更则跳过本维」—— 豁免 ≠ 有替代 。于是「历史回…
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 1
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 纯后端逻辑完整性对照表（无页面变更需求的审查单一真相源） 为什么存在 ： interaction-path-matrix.md 只对"有页面的写操作"设计了完整清单（7 帧）。其余类型走到 completeness-checker
    F 维会命中「纯后端标⚠️无页面变更则跳过本维」—— 豁免 ≠ 有替代 。于是「历史回…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists

## 定义
纯后端逻辑完整性对照表（无页面变更需求的审查单一真相源） 为什么存在 ： interaction-path-matrix.md 只对"有页面的写操作"设计了完整清单（7 帧）。其余类型走到 completeness-checker F 维会命中「纯后端标⚠️无页面变更则跳过本维」—— 豁免 ≠ 有替代 。于是「历史回…

## 结构
### 纯后端逻辑完整性对照表（无页面变更需求的审查单一真相源）

> **为什么存在**：`interaction-path-matrix.md` 只对"有页面的写操作"设计了完整清单（7 帧）。其余类型走到 `completeness-checker` F 维会命中「纯后端标⚠️无页面变更则跳过本维」——**豁免 ≠ 有替代**。于是「历史回刷被塞进展示类、bug 被塞进消费写类、集成靠因子勉强兜」= 被漏审。本表补上这个空跳过：**纯后端功能点按其类型走一张专属对照表**，让 completeness 新增的 **I 维（纯后端逻辑完整性）** 有可勾判据可引，而不是整体跳过。
>
> 被引用（只引用不复制，逐条对照）：
> - `common/skills/sep-completeness-checker/SKILL.md` I 维（纯后端逻辑完整性核对）
> - `common/skills/sep-extract-pipeline/SKILL.md` Step2.5（识别到 计算/批处理/集成/迁移/bug → 走本表对应节）
> - `domains/finance/skills/sep-prd-reviewer/SKILL.md` D7（按 overlay 类型查弱项）
>
> **守宪法**：本表**不新开需求主类型**（`requirement-type-spines.md` L242 铁律「不能再开新类」）。这里的 5 类是"纯后端功能点的常见形态"，挂在四主类 + overlay 之上作审查视角，不进轴1的 MECE 枚举。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#文件引言` |

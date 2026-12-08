---
schema_version: 1
id: COMMON-RULE-020
type: business-rule
title: interaction-path-matrix
domain: common
tags:
- interaction-path-matrix
- 交互路径帧矩阵
- 原型
- 完整性单一真相源
- 单一真相源
- 本文件定义
- 一个写操作类功能点的原型
- 交付版
summary: 交互路径帧矩阵（原型/§3A 完整性单一真相源） 单一真相源 。本文件定义"一个写操作类功能点的原型/交付版 §3A，必须画全哪 7 帧"，每帧配 可数判据 （grep 或数图，不判"够不够细"）。 被引用（只引用不复制，逐帧对照，缺帧即不合格）：
  - domains/finance/skills/sep-proto…
confidence: tentative
source_refs:
- common/knowledge/interaction-path-matrix.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:interaction-path-matrix.md
  legacy_type: section
  legacy_path: common/knowledge/interaction-path-matrix.md
  legacy_line: 1
  legacy_end_line: 15
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 交互路径帧矩阵（原型/§3A 完整性单一真相源） 单一真相源 。本文件定义"一个写操作类功能点的原型/交付版 §3A，必须画全哪 7 帧"，每帧配 可数判据 （grep 或数图，不判"够不够细"）。 被引用（只引用不复制，逐帧对照，缺帧即不合格）：
    - domains/finance/skills/sep-proto…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# interaction-path-matrix

## 定义
交互路径帧矩阵（原型/§3A 完整性单一真相源） 单一真相源 。本文件定义"一个写操作类功能点的原型/交付版 §3A，必须画全哪 7 帧"，每帧配 可数判据 （grep 或数图，不判"够不够细"）。 被引用（只引用不复制，逐帧对照，缺帧即不合格）： - domains/finance/skills/sep-proto…

## 结构
### 交互路径帧矩阵（原型/§3A 完整性单一真相源）

> **单一真相源**。本文件定义"一个写操作类功能点的原型/交付版 §3A，必须画全哪 7 帧"，每帧配**可数判据**（grep 或数图，不判"够不够细"）。
>
> 被引用（只引用不复制，逐帧对照，缺帧即不合格）：
> - `domains/finance/skills/sep-prototype-generate/SKILL.md` Phase 0 step6（出图覆盖目标）
> - `common/skills/sep-completeness-checker/SKILL.md` F 维（§3A 投影完整性核对）
> - `node-contracts/scenario/prototype.yaml` qualityGates（原型节点验收）
>
> **为什么存在**：现机制（上述两 skill + 契约）用散文说"应覆盖全状态""不许只画 happy path"，无**可数的强制帧清单**，执行时被跳过——PRD-2026-009 的三份并行原型（base/c/cold）同时漏掉两类帧：①「发起本流程的按钮在真实入口页的哪个位置」②「二次确认点了确认之后系统回什么」。本矩阵把完整交互路径固化成可数清单，让"漏帧"变成能 grep/能数图判定的事实，而非主观判断。
>
> **适用边界**：写操作类功能点（新增/编辑/删除/提交/撤销）。纯展示类功能点只需第 1、5、7 帧（入口发起/主体列表/空态），豁免填写—提交—确认链。纯后端无页面变更需求整体豁免（§3A 标「本需求无页面变更」）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/interaction-path-matrix.md#文件引言` |

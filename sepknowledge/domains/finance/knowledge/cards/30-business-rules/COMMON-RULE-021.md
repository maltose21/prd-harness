---
schema_version: 1
id: COMMON-RULE-021
type: business-rule
title: interaction-path-matrix · 零、怎么用（3…
domain: common
tags:
- interaction-path-matrix
- 零、怎么用（30 秒）
- common
- common:interaction-path-matrix.md#零、怎么用（30 秒）
summary: 零、怎么用（30 秒）
confidence: tentative
source_refs:
- common/knowledge/interaction-path-matrix.md#零、怎么用（30 秒）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:interaction-path-matrix.md#零、怎么用（30 秒）
  legacy_type: section
  legacy_path: common/knowledge/interaction-path-matrix.md
  legacy_line: 16
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 零、怎么用（30 秒）
  conclusion: 零、怎么用（30 秒）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# interaction-path-matrix · 零、怎么用（3…

## 定义
零、怎么用（30 秒）

## 结构
#### 零、怎么用（30 秒）

1. 对一个写操作功能点，**逐帧走下面 7 行**，每帧用"怎么判缺"列的**可数判据**核对 §3A 原文 / 原型 html / 引用的 png。
2. **判据只有两种手段**，都可复核：
   - **数图**：数 §3A 引用的 png 张数、数原型 html 里的状态块（`id="s*"` / `class="state"` / `class="screen"` / `class="state-block"`）。
   - **grep**：在 §3A 原文或 html 里 grep 指定 token/正则，命中数 0 = 缺。
3. **缺一帧即不合格**，报"缺 第N帧 {帧名}"并退回补。每帧判据都是可数事实（grep 命中数 / 图张数），不用无判据的模糊措辞。
4. **两帧最易漏、单独加强判据**（见 §二）：第 1 帧「入口发起」、第 6 帧「确认后结果」。三个 009 原型都栽在这两帧。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/interaction-path-matrix.md#零、怎么用（30 秒）` |

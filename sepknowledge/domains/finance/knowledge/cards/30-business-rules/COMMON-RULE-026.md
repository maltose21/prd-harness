---
schema_version: 1
id: COMMON-RULE-026
type: business-rule
title: interaction-path-matrix · 三、来源（外部…
domain: common
tags:
- interaction-path-matrix
- 三、来源（外部设计规范，判据的理论依据）
- common
- common:interaction-path-matrix.md#三、来源（外部设计规范，判据的理论依据）
summary: 三、来源（外部设计规范，判据的理论依据）
confidence: tentative
source_refs:
- common/knowledge/interaction-path-matrix.md#三、来源（外部设计规范，判据的理论依据）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:interaction-path-matrix.md#三、来源（外部设计规范，判据的理论依据）
  legacy_type: section
  legacy_path: common/knowledge/interaction-path-matrix.md
  legacy_line: 68
  legacy_end_line: 74
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、来源（外部设计规范，判据的理论依据）
  conclusion: 三、来源（外部设计规范，判据的理论依据）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# interaction-path-matrix · 三、来源（外部…

## 定义
三、来源（外部设计规范，判据的理论依据）

## 结构
#### 三、来源（外部设计规范，判据的理论依据）

本矩阵的"必须画全哪些帧"不是拍脑袋，对齐三份公认的界面完整性规范：

1. **UI Stack / 5 States**（Scott Hurff）——任何界面都有 5 种状态：Blank(空态) / Loading / Partial / Error(异常态) / Ideal(理想态)。本矩阵第 3 帧=Error、第 5 帧含 Blank、第 4/7 帧=操作后的 Ideal 结果态。https://www.scotthurff.com/posts/why-your-user-interface-is-awkward-youre-ignoring-the-ui-stack/
2. **Ant Design 设计原则**（确定性/意义感/生长性/自然）——"确定性"要求每个操作有明确的结果反馈；本矩阵第 4/7 帧（提交结果、确认后结果）即"操作—反馈"闭环的落地。https://ant.design/docs/spec/introduce-cn
3. **Nielsen Norman Group — 空态与错误信息设计**——空态需引导下一步、错误需说明原因与恢复路径；本矩阵第 5 帧（空态）、第 3 帧（异常态）对应。https://www.nngroup.com/articles/empty-state-interface-design/

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/interaction-path-matrix.md#三、来源（外部设计规范，判据的理论依据）` |

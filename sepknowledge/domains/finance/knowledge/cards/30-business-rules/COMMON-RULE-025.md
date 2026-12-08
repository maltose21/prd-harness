---
schema_version: 1
id: COMMON-RULE-025
type: business-rule
title: interaction-path-matrix · ★ 第 6 帧…
domain: common
tags:
- interaction-path-matrix
- ★ 第 6 帧「确认后结果帧」——不能只
- common
- common:interaction-path-matrix.md#★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗
summary: ★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗
confidence: tentative
source_refs:
- common/knowledge/interaction-path-matrix.md#★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:interaction-path-matrix.md#★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗
  legacy_type: section
  legacy_path: common/knowledge/interaction-path-matrix.md
  legacy_line: 58
  legacy_end_line: 67
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: ★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗
  conclusion: ★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# interaction-path-matrix · ★ 第 6 帧…

## 定义
★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗

## 结构
##### ★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗

- **病灶**：原型画了"批量撤销二次确认"弹窗（第 6 帧的前半：确认），就停了。**点"确认撤销"之后**的成功提示、列表里被撤销的条目变成"已撤销"/从待执行消失——这一帧没画。用户视角里"点完确认→世界怎么变"是空白。
- **可数判据（两项，缺任一即缺）**：
  1. **确认后成功提示**：grep「撤销成功\|已撤销\|删除成功\|操作成功\|已完成」命中≥1（须是"确认之后"的反馈，不是确认弹窗里的"将撤销 N 条"预告）。
  2. **列表刷新态**：有一帧列表呈现被撤销行的**终态**——「已撤销/已取消」出现在列表状态列（grep 在列表帧命中≥1），或被撤销条目从"待执行"列表消失。
- **易混淆点（防作弊）**：二次确认弹窗里的"待执行 20 条**将被**撤销"是**预告**（属第 6 帧前半），不是"确认后结果"。列表里预置的"已撤销（历史单条）"示例行是**基线数据**，不是"本次撤销后的刷新反馈"。两者都不能算第 7 帧已覆盖。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/interaction-path-matrix.md#★ 第 6 帧「确认后结果帧」——不能只画到确认弹窗` |

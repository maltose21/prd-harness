---
schema_version: 1
id: FINANCE-RULE-525
type: business-rule
title: gap-judgment · 四、判定也要过对抗（防自己判浅）
domain: finance
tags:
- gap-judgment
- 四、判定也要过对抗（防自己判浅）
- finance
- finance:gap-judgment.md#四、判定也要过对抗（防自己判浅）
summary: 四、判定也要过对抗（防自己判浅）
confidence: tentative
source_refs:
- domains/finance/knowledge/gap-judgment.md#四、判定也要过对抗（防自己判浅）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:gap-judgment.md#四、判定也要过对抗（防自己判浅）
  legacy_type: section
  legacy_path: domains/finance/knowledge/gap-judgment.md
  legacy_line: 65
  legacy_end_line: 75
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、判定也要过对抗（防自己判浅）
  conclusion: 四、判定也要过对抗（防自己判浅）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# gap-judgment · 四、判定也要过对抗（防自己判浅）

## 定义
四、判定也要过对抗（防自己判浅）

## 结构
#### 四、判定也要过对抗（防自己判浅）

判定产出后，交一个**上下文干净、带 codegraph 的对抗 subagent**，让它反问：
- "现有能力**真的完全**覆盖诉求吗？还是只覆盖了一部分（如只支持单时段、诉求要多时段）？"
- "判'要改底层'——**有没有现成解法被你漏掉**？（去查全枚举/两个仓）"
- 对抗发现"其实有现成能力" → 判定档位从"要改底层"回退到"复用/配置"（步间 loop）。

真实价值：限购案例里，正是对抗 subagent 查出 `BIND_MAIN_ACTIVITY_LIMIT` 才拦住了错误。**判定的对抗不是走形式，是靠独立查代码打穿"想当然的 gap"。**

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/gap-judgment.md#四、判定也要过对抗（防自己判浅）` |

---
schema_version: 1
id: COMMON-RULE-073
type: business-rule
title: requirements-dimensions · 一、设计原则
domain: common
tags:
- requirements-dimensions
- 一、设计原则
- common
- common:requirements-dimensions.md#一、设计原则
summary: 一、设计原则
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#一、设计原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#一、设计原则
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 9
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、设计原则
  conclusion: 一、设计原则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 一、设计原则

## 定义
一、设计原则

## 结构
#### 一、设计原则

1. **BRD 是触发器，不是标准** — BRD 可能模糊、遗漏、矛盾。真正的标准是：知识库事实 + PM 确认的补全 + 领域常识
2. **维度分解是确定性操作** — 加载模块知识 → 读"必确认维度" → 逐项检查 BRD 是否覆盖 → 未覆盖的生成追问
3. **不追问 = 有依据** — 只有知识库已有明确答案、或 BRD 已覆盖时才跳过追问
4. **维度从实践积累** — 每次 PM 纠正"你怎么没问 XX"，就往对应模块的维度表加一行

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#一、设计原则` |

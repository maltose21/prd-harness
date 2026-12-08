---
schema_version: 1
id: COMMON-RULE-077
type: business-rule
title: requirements-dimensions · 字段说明
domain: common
tags:
- requirements-dimensions
- 字段说明
- common
- common:requirements-dimensions.md#字段说明
summary: 字段说明
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#字段说明
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#字段说明
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 52
  legacy_end_line: 62
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 字段说明
  conclusion: 字段说明
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 字段说明

## 定义
字段说明

## 结构
##### 字段说明

| 字段 | 含义 | 填写要求 |
|------|------|---------|
| 维度 | 必须明确的决策点 | 用问题形式或概念名 |
| 可选值 | 该维度的所有可能取值 | 穷举，含"不适用"选项 |
| 判断依据 | 为什么必须确认这个维度 | 引用知识库事实/历史教训/learned-rule |
| 不确认的后果 | 如果跳过会导致什么 | 具体描述：遗漏功能点/混写路径/逻辑冲突 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#字段说明` |

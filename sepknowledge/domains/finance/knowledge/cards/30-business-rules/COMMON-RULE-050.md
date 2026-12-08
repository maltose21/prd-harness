---
schema_version: 1
id: COMMON-RULE-050
type: business-rule
title: prd-standard · 三层定义
domain: common
tags:
- prd-standard
- 三层定义
- common
- common:prd-standard.md#三层定义
summary: 三层定义
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#三层定义
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md#三层定义
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 12
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三层定义
  conclusion: 三层定义
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · 三层定义

## 定义
三层定义

## 结构
#### 三层定义

| 层级 | 含义 | 交付条件 | 适用场景 |
|------|------|---------|---------|
| L0 | 最低可交付 | 结构完整 + 无代码泄露 + 阶段化来源处理（draft 有溯源；deliver 零溯源） | 紧急需求/PM催促 |
| L1 | 标准质量 | L0 + 规则准确 + 方案可行 + 边界明确 | 正常迭代 |
| L2 | 卓越质量 | L1 + 数据流自洽 + 无遗漏 + 历史坑已处理 | 重要功能/跨系统 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#三层定义` |

---
schema_version: 1
id: COMMON-RULE-072
type: business-rule
title: requirements-dimensions
domain: common
tags:
- requirements-dimensions
- 需求分析必确认维度规范
- 需求输入的充分性评估规范
- 解决
- 不完整
- 有遗漏
- 的问题
- 本文件定义通用兜底维度
summary: 需求分析必确认维度规范 BRD/需求输入的充分性评估规范。解决"BRD 不完整、有遗漏"的问题。 本文件定义通用兜底维度 + 模块级维度的结构规范。 来源：移植自卡中台。词汇适配积分商城，新增双架构维度。 ---
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 1
  legacy_end_line: 8
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求分析必确认维度规范 BRD/需求输入的充分性评估规范。解决"BRD 不完整、有遗漏"的问题。 本文件定义通用兜底维度 + 模块级维度的结构规范。 来源：移植自卡中台。词汇适配积分商城，新增双架构维度。 ---
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions

## 定义
需求分析必确认维度规范 BRD/需求输入的充分性评估规范。解决"BRD 不完整、有遗漏"的问题。 本文件定义通用兜底维度 + 模块级维度的结构规范。 来源：移植自卡中台。词汇适配积分商城，新增双架构维度。 ---

## 结构
### 需求分析必确认维度规范

> BRD/需求输入的充分性评估规范。解决"BRD 不完整、有遗漏"的问题。
> 本文件定义通用兜底维度 + 模块级维度的结构规范。
> 来源：移植自卡中台。词汇适配积分商城，新增双架构维度。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#文件引言` |

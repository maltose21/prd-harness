---
schema_version: 1
id: COMMON-RULE-124
type: business-rule
title: thinking-patterns-framework · M17…
domain: common
tags:
- thinking-patterns-framework
- 'M17: 失败原因分类编码'
- common
- 'common:thinking-patterns-framework.md#M17: 失败原因分类编码'
summary: 'M17: 失败原因分类编码'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M17: 失败原因分类编码'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M17: 失败原因分类编码'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 301
  legacy_end_line: 315
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M17: 失败原因分类编码'
  conclusion: 'M17: 失败原因分类编码'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M17…

## 定义
M17: 失败原因分类编码

## 结构
##### M17: 失败原因分类编码

**触发**：功能涉及多系统协同，任一环节可能失败

**PM 应展开**：
- 按调用链环节分组失败原因（如 积分扣减相关/库存相关/履约相关/其他）
- 每组用业务语言描述失败场景（不写具体错误码数值）
- 标注对用户的影响（阻断？有提示？降级展示？）

**颗粒度标准**：每个调用环节至少列出"正常失败"（预期的业务拒绝）和"异常失败"（系统级故障）两类。

**生成时自问**：这个功能调了哪些系统？每个系统调用失败时用户看到什么？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M17: 失败原因分类编码` |

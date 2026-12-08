---
schema_version: 1
id: FINANCE-RULE-547
type: business-rule
title: requirement-analysis-spines · 一、字…
domain: finance
tags:
- requirement-analysis-spines
- 一、字段定义
- finance
- finance:requirement-analysis-spines.md#一、字段定义
summary: 一、字段定义
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#一、字段定义
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-analysis-spines.md#一、字段定义
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 18
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、字段定义
  conclusion: 一、字段定义
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-analysis-spines · 一、字…

## 定义
一、字段定义

## 结构
#### 一、字段定义

每条失效模式四字段：
- **触发**：输入里什么业务动词/表述启动这条检测
- **破坏半径**：★1-5，**人工预估，待进化飞轮用"环-暴露"数据校准**——不是频次实证
- **怎么查**：能指现有资产就写"调 XX 的 Y 要素"；不能就写清查法
- **业务可答性分流**：意图层→问业务方（去黑话）/ 机制层→标 [研发]（非阻塞）/ 已知层→auto-resolve（先查 KB）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-analysis-spines.md#一、字段定义` |

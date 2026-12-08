---
schema_version: 1
id: FINANCE-RULE-546
type: business-rule
title: requirement-analysis-spines · 零、怎…
domain: finance
tags:
- requirement-analysis-spines
- 零、怎么用（30秒）
- finance
- finance:requirement-analysis-spines.md#零、怎么用（30秒）
summary: 零、怎么用（30秒）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#零、怎么用（30秒）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-analysis-spines.md#零、怎么用（30秒）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 11
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 零、怎么用（30秒）
  conclusion: 零、怎么用（30秒）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-analysis-spines · 零、怎…

## 定义
零、怎么用（30秒）

## 结构
#### 零、怎么用（30秒）

1. 对每个需求项，扫下方种子清单的「触发」列——命中业务动词/表述就启动该条检测。
2. 按「怎么查」执行：能指向现有资产（spines 某要素 / XM-x / thinking-factors 因子 / learned-rules）的就去调，调不到的按写明的查法查。
3. 命中缺失 → 按「破坏半径」排序、按「业务可答性分流」决定问谁。
4. 判不准类型时，默认多打不漏，标 ⚠️ 待确认。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-analysis-spines.md#零、怎么用（30秒）` |

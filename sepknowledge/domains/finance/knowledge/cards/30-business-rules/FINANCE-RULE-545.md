---
schema_version: 1
id: FINANCE-RULE-545
type: business-rule
title: requirement-analysis-spines
domain: finance
tags:
- requirement-analysis-spines
- 需求分析失效模式库
- 积分商城域
- 证伪视角
- 定位
- 一份给人读
- 也能让
- 在对话里手动跑的清单
summary: 需求分析失效模式库（积分商城域·证伪视角） 定位 ：一份给人读、也能让 Claude 在对话里手动跑的清单。与 requirement-type-spines.md （ 建构视角 ：该类需求要写什么）互补——本文件是 证伪视角
  ：哪里会塌。 它做什么 ：把 PRD 检查能力（Reviewer D1-D7 检测维度 +…
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-analysis-spines.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 1
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求分析失效模式库（积分商城域·证伪视角） 定位 ：一份给人读、也能让 Claude 在对话里手动跑的清单。与 requirement-type-spines.md （ 建构视角 ：该类需求要写什么）互补——本文件是
    证伪视角 ：哪里会塌。 它做什么 ：把 PRD 检查能力（Reviewer D1-D7 检测维度 +…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-analysis-spines

## 定义
需求分析失效模式库（积分商城域·证伪视角） 定位 ：一份给人读、也能让 Claude 在对话里手动跑的清单。与 requirement-type-spines.md （ 建构视角 ：该类需求要写什么）互补——本文件是 证伪视角 ：哪里会塌。 它做什么 ：把 PRD 检查能力（Reviewer D1-D7 检测维度 +…

## 结构
### 需求分析失效模式库（积分商城域·证伪视角）

> **定位**：一份给人读、也能让 Claude 在对话里手动跑的清单。与 `requirement-type-spines.md`（**建构视角**：该类需求要写什么）互补——本文件是**证伪视角**：哪里会塌。
>
> **它做什么**：把 PRD 检查能力（Reviewer D1-D7 检测维度 + spines + 22 类因子族 + 33 篇历史 PRD 实证盲区），从"检查写好的 PRD"（Phase 2 evaluate）**前移到"检查 business 刚提的需求"**（Phase 0），并给问题排"不修会捅多大篓子"的优先级（破坏半径）。
>
> **它不做什么**：不复述 requirement-type-spines 的"该类需求要写什么"。能指向现有资产的就指向（spines 某要素 / XM 规则 / learned-rules / thinking-factors 因子），避免双写。
>
> **北极星**：把本来拖到产研评审才暴露的需求问题，前移到需求提出的当场。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-analysis-spines.md#文件引言` |

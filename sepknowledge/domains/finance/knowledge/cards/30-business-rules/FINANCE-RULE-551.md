---
schema_version: 1
id: FINANCE-RULE-551
type: business-rule
title: requirement-analysis-spines · 五、防…
domain: finance
tags:
- requirement-analysis-spines
- 五、防假性关闭（业务方答意图 ≠ 机制项
- finance
- finance:requirement-analysis-spines.md#五、防假性关闭（业务方答意图 ≠ 机制项解决）
summary: 五、防假性关闭（业务方答意图 ≠ 机制项解决）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#五、防假性关闭（业务方答意图 ≠ 机制项解决）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-analysis-spines.md#五、防假性关闭（业务方答意图 ≠ 机制项解决）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 57
  legacy_end_line: 64
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、防假性关闭（业务方答意图 ≠ 机制项解决）
  conclusion: 五、防假性关闭（业务方答意图 ≠ 机制项解决）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-analysis-spines · 五、防…

## 定义
五、防假性关闭（业务方答意图 ≠ 机制项解决）

## 结构
#### 五、防假性关闭（业务方答意图 ≠ 机制项解决）

风险：业务方答了"重复算一次"（意图），但"MQ 重投导致双发权益"（研发机制）并没被解决。意图答案**不得**当作机制项的关闭凭证。

机制化（复用 completeness-checker 关联触发模式）：每条失效模式编码成"触发动词 → 必须存在配对的 [研发] 机制项"。业务方答完意图后，对应 [研发] 机制项保持 OPEN（AGENTS.md/CLAUDE.md 既有语义：[研发] 项标记待确认、不阻塞、不被"关闭"）。

收敛判据："问题清零"只数阻塞型 [产品] 问题，**排除 [研发] 机制项**——机制项不阻塞 Phase 进入，但始终可见。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-analysis-spines.md#五、防假性关闭（业务方答意图 ≠ 机制项解决）` |

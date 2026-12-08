---
schema_version: 1
id: JOBS-RULE-004
type: business-rule
title: 工具可查询去年用户余额，年度过期依赖历史余额快照
domain: jobs
tags:
- 工具可查询去年用户余额
- 年度过期依赖历史余额快照
- 台账
- 明细
- 流水
- expire
- balance
- jobs
summary: 工具可查询去年用户余额，年度过期依赖历史余额快照
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R003
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasStep1Action.queryUserLastYearBalance
  source: code
  repo: jbeanAccount
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 工具可查询去年用户余额，年度过期依赖历史余额快照
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 工具可查询去年用户余额，年度过期依赖历史余额快照

## 定义
工具可查询去年用户余额，年度过期依赖历史余额快照

## 结构
- [jbeanAccount-R003] `ExpireJpeasStep1Action.queryUserLastYearBalance`：工具可查询去年用户余额，年度过期依赖历史余额快照(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#业务规则要点` |

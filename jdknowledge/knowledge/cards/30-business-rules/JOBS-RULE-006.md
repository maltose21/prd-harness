---
schema_version: 1
id: JOBS-RULE-006
type: business-rule
title: 月度余额也会保存，补算需求要说明月份
domain: jobs
tags:
- 月度余额也会保存
- 补算需求要说明月份
- 台账
- 明细
- 流水
- 查询
- 过期
- expire
summary: 月度余额也会保存，补算需求要说明月份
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
  legacy_id: jbeanAccount-R005
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasToolAction.saveUserMonthBalance
  source: code
  repo: jbeanAccount
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 月度余额也会保存，补算需求要说明月份
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 月度余额也会保存，补算需求要说明月份

## 定义
月度余额也会保存，补算需求要说明月份

## 结构
- [jbeanAccount-R005] `ExpireJpeasToolAction.saveUserMonthBalance`：月度余额也会保存，补算需求要说明月份(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#业务规则要点` |

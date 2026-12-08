---
schema_version: 1
id: SEP-RULE-076
type: business-rule
title: 规则表达式是独立查询结果，试算需求不能只看渠道
domain: sep
tags:
- 规则表达式是独立查询结果
- 试算需求不能只看渠道
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 规则表达式是独立查询结果，试算需求不能只看渠道
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R003
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: DeductionRuleManager.queryRuleExpression
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 规则表达式是独立查询结果，试算需求不能只看渠道
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 规则表达式是独立查询结果，试算需求不能只看渠道

## 定义
规则表达式是独立查询结果，试算需求不能只看渠道

## 结构
- [jposMiddleware-R003] `DeductionRuleManager.queryRuleExpression`：规则表达式是独立查询结果，试算需求不能只看渠道(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#业务规则要点` |

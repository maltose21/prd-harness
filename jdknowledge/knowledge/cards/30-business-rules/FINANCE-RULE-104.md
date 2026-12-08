---
schema_version: 1
id: FINANCE-RULE-104
type: business-rule
title: 抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和…
domain: finance
tags:
- 抵扣/国补规则按站点和渠道查询
- 规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R012
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: RuleQueryApiImpl.queryRule
  source: TRD-批次3
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次3-jingbean-core
  conclusion: 抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和…

## 定义
抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口

## 结构
- [jingbean-core-R012] `RuleQueryApiImpl.queryRule`：抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口(来源:TRD-2025-Q3-16-指数国补上线,代码已验证RuleQueryApiImpl.queryRule,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |

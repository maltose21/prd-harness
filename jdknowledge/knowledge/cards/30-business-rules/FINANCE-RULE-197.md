---
schema_version: 1
id: FINANCE-RULE-197
type: business-rule
title: 新增/mkt/getMktTasks按mktId查询子任务，返回t…
domain: finance
tags:
- 新增/mkt/getMktTasks按mktId查询子任务
- 返回taskId及一二三级费效
- 供接口/定向活动创建页选择
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 新增/mkt/getMktTasks按mktId查询子任务，返回taskId及一二三级费效，供接口/定向活动创建页选择
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R010
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: MktActivityAction.queryMktTasks
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: rule
  trigger: TRD-批次4-newadmin.jpos
  conclusion: 新增/mkt/getMktTasks按mktId查询子任务，返回taskId及一二三级费效，供接口/定向活动创建页选择
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新增/mkt/getMktTasks按mktId查询子任务，返回t…

## 定义
新增/mkt/getMktTasks按mktId查询子任务，返回taskId及一二三级费效，供接口/定向活动创建页选择

## 结构
- [newadmin.jpos-R010] `MktActivityAction.queryMktTasks`：新增/mkt/getMktTasks按mktId查询子任务，返回taskId及一二三级费效，供接口/定向活动创建页选择(来源:TRD-2026-H1-21-京豆MKT编号,代码已验证MktActivityAction.queryMktTasks,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos` |

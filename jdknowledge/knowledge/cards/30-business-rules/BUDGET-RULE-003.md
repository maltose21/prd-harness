---
schema_version: 1
id: BUDGET-RULE-003
type: business-rule
title: 业务账户可查询，涉及预算/豆池需求需先查账户
domain: budget
tags:
- 业务账户可查询
- 涉及预算/豆池需求需先查账户
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
- 活动申请
summary: 业务账户可查询，涉及预算/豆池需求需先查账户
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp-R002
  legacy_type: rule
  legacy_path: applications/jingbean_erp/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: JingbeanServiceImpl.queryBusinessAccounts
  source: code
  repo: jingbean_erp
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 业务账户可查询，涉及预算/豆池需求需先查账户
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 业务账户可查询，涉及预算/豆池需求需先查账户

## 定义
业务账户可查询，涉及预算/豆池需求需先查账户

## 结构
- [jingbean_erp-R002] `JingbeanServiceImpl.queryBusinessAccounts`：业务账户可查询，涉及预算/豆池需求需先查账户(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/business-rules.md#业务规则要点` |
